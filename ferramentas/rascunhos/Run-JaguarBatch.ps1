<#
.SYNOPSIS
Orquestrador em lote para extração de matrizes de cobertura com Jaguar 2 no benchmark Bugs.jar.
#>

# ==========================================
# 1. Configurações do Ambiente
# ==========================================
# Usa o diretório atual onde o script está sendo executado
$RepoDirAbs =$PSScriptRoot 

# Caminho para o JAR do Jaguar 2 e pasta de destino das matrizes
$JaguarJar = ".\jaguar2.jar" 
$OutputDir = ".\matrizes_consolidadas" 

# Garante caminhos absolutos para a JVM
if (Test-Path $JaguarJar) {
    $JaguarJarAbs = (Resolve-Path$JaguarJar -ErrorAction Stop).Path
} else {
    Write-Host "[ERRO] Arquivo jaguar2.jar não encontrado no caminho: $JaguarJar" -ForegroundColor Red
    exit
}

if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir | Out-Null
}
$OutputDirAbs = (Resolve-Path$OutputDir).Path

# Obtém a lista de branches do Bugs.jar relacionados ao Maven automaticamente
Set-Location $RepoDirAbs$DefectBranches = git branch -a | Select-String "maven" | ForEach-Object { 
    $_.ToString().Trim().Replace("remotes/origin/", "").Replace("* ", "") 
} | Select-Object -Unique

if ($DefectBranches.Count -eq 0) {
    # Lista fallback caso os branches não sejam listados via git
    $DefectBranches = @(
        "bugs-dot-jar-maven-3.0.4",
        "bugs-dot-jar-maven-3.3.9"
    )
}

# ==========================================
# 2. Loop de Execução
# ==========================================
foreach ($Branch in$DefectBranches) {
    Write-Host "==========================================================" -ForegroundColor Cyan
    Write-Host "Iniciando processamento do defeito: $Branch" -ForegroundColor Cyan
    
    # 1. Limpeza e Checkout
    Write-Host "-> Limpando repositório e fazendo checkout..." -ForegroundColor Yellow
    git reset --hard HEAD | Out-Null
    git clean -fdx | Out-Null
    git checkout $Branch | Out-Null
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERRO] Falha ao fazer checkout do branch $Branch. Pulando..." -ForegroundColor Red
        continue
    }

    # 2. Preparação dos plugins e módulos internos
    Write-Host "-> Compilando infraestrutura base (ignorando testes)..." -ForegroundColor Yellow
    $installProcess = Start-Process -FilePath "mvn" -ArgumentList "clean", "install", "-DskipTests" -PassThru -Wait -NoNewWindow
    
    if ($installProcess.ExitCode -ne 0) {
        Write-Host "[AVISO] Falha na compilação base do $Branch." -ForegroundColor DarkYellow
    }

    # 3. Execução dos testes instrumentados pelo Jaguar 2
    $MatrixOutputFile = Join-Path$RepoDirAbs "target\jaguar-matrix.xml"
    $JaguarArgs = "-javaagent:`"$JaguarJarAbs`"=output=`"$MatrixOutputFile`",includes=*"
    
    Write-Host "-> Executando suíte de testes com Jaguar 2..." -ForegroundColor Yellow
    
    $testArgs = @(
        "test",
        "-Dmaven.test.failure.ignore=true",
        "-DargLine=$JaguarArgs"
    )
    
    # Timeout de 10 minutos por defeito para evitar travamentos
    $timeoutSeconds = 600 
    $testProcess = Start-Process -FilePath "mvn" -ArgumentList $testArgs -PassThru -NoNewWindow
    
    $testProcess \vert{} Wait-Process -Timeout$timeoutSeconds -ErrorAction SilentlyContinue
    
    if (-not $testProcess.HasExited) {
        Write-Host "[ERRO] Timeout atingido para $Branch. Encerrando processo Maven..." -ForegroundColor Red
        $testProcess | Stop-Process -Force
    }

    # 4. Coleta da matriz gerada
    if (Test-Path $MatrixOutputFile) {
        $SafeBranchName =$Branch -replace "[^a-zA-Z0-9\-\.]", "_"
        $FinalDest = Join-Path $OutputDirAbs "Matrix_${SafeBranchName}.xml"
        
        Move-Item -Path $MatrixOutputFile -Destination$FinalDest -Force
        Write-Host "[SUCESSO] Matriz salva em: $FinalDest" -ForegroundColor Green
    } else {
        Write-Host "[ERRO] Jaguar 2 não gerou a matriz para $Branch." -ForegroundColor Red
    }
}

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "Extração em lote finalizada!" -ForegroundColor Cyan
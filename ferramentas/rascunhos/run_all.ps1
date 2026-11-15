$root_dir = "E:\Documentos\GitHub\bugs-dot-jar"
Write-Host "🔍 Procurando por projetos Maven (pom.xml) em $root_dir..." -ForegroundColor Cyan

$pom_files = Get-ChildItem -Path $root_dir -Recurse -Filter "pom.xml"

foreach ($pom in $pom_files) {
    $project_dir = $pom.DirectoryName
    Write-Host "
----------------------------------------" -ForegroundColor Yellow
    Write-Host "📂 Processando projeto: $project_dir" -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow

    Set-Location -Path $project_dir

    try {
        Write-Host "Executando Maven..." -ForegroundColor Green
        mvn test
    } catch {
        Write-Host "[Erro] Falha ao processar o projeto em $project_dir" -ForegroundColor Red
    }
}

Set-Location -Path $root_dir
Write-Host "
✨ Varredura e execução em massa concluídas!" -ForegroundColor Cyan
# Uso: run_bug.ps1 -Project commons-math -Branch bugs-dot-jar_MATH-1005_91d280b7
# Para cada bug: checkout, mvn test (Maven), Jaguar 1 (control-flow) e comparacao com .bugs-dot-jar/test-results.txt
param([Parameter(Mandatory)][string]$Project, [Parameter(Mandatory)][string]$Branch,
      [int]$MvnTimeoutMin = 20, [int]$JaguarTimeoutMin = 30)
$ErrorActionPreference = 'Continue'
$Root   = 'E:\Documentos\GitHub\bugs-dot-jar'
$Tools  = "$Root\relatorios_cobertura\_tools\jaguar"
$JagJar = "$Tools\br.usp.each.saeg.jaguar.core\target\br.usp.each.saeg.jaguar.core-1.0.0-jar-with-dependencies.jar"
$Agent  = "$Tools\br.usp.each.saeg.jaguar.plugin\lib\jacocoagent.jar"
$Out    = "$Root\relatorios_cobertura\$Project\" + ($Branch -replace '^origin/','')
$Dir    = "$Root\$Project"
New-Item -ItemType Directory -Force $Out | Out-Null
$sum = [ordered]@{ project=$Project; branch=$Branch }

Set-Location $Dir
# checkout simples (sem -f / clean): aborta se houver alteracoes locais rastreadas
if (git status --porcelain --untracked-files=no) { $sum.checkout = 'ABORTADO: alteracoes locais'; $sum | ConvertTo-Json -Compress; return }
git checkout -q --detach $Branch 2>&1 | Out-Null
$sum.checkout = ((git rev-parse HEAD) -eq (git rev-parse $Branch))

# --- Maven ---
$mvnLog = "$Out\maven.log"
$p = Start-Process cmd -ArgumentList "/c mvn test -B -Dmaven.test.failure.ignore=true -Drat.skip=true -Dcheckstyle.skip=true -Djacoco.skip=true -DargLine= > `"$mvnLog`" 2>&1" -PassThru -WindowStyle Hidden
if (-not $p.WaitForExit($MvnTimeoutMin*60000)) { taskkill /F /T /PID $p.Id | Out-Null; $sum.maven = 'TIMEOUT' }
else {
  $t = Get-Content $mvnLog -ErrorAction SilentlyContinue
  $res = $t | Select-String 'Tests run:.*Fail' | Select-Object -Last 1
  $sum.maven = if ($t -match 'BUILD SUCCESS') { 'BUILD SUCCESS' } elseif ($t -match 'BUILD FAILURE') { 'BUILD FAILURE' } else { 'UNKNOWN' }
  $sum.maven_tests = if ($res) { $res.Line.Trim() } else { 'n/a' }
}
# testes que falharam segundo o Maven (surefire)
$failMvn = @()
Get-ChildItem -Recurse -Filter 'TEST-*.xml' -Path $Dir -ErrorAction SilentlyContinue | ForEach-Object {
  $x = [xml](Get-Content $_.FullName -Raw -ErrorAction SilentlyContinue)
  foreach ($tc in $x.testsuite.testcase) { if ($tc.failure -or $tc.error) { $failMvn += "$($tc.classname)#$($tc.name)" } }
}
$failMvn | Sort-Object -Unique | Set-Content "$Out\maven_failed_tests.txt"

# --- Referencia do repositorio (bugs.jar) ---
$ref = "$Dir\.bugs-dot-jar\test-results.txt"
if (Test-Path $ref) {
  Copy-Item $ref "$Out\repo_test-results.txt" -Force
  Copy-Item "$Dir\.bugs-dot-jar\developer-patch.diff" "$Out\developer-patch.diff" -Force -ErrorAction SilentlyContinue
  $r = Get-Content $ref | Select-String 'Tests run:.*Fail' | Select-Object -Last 1
  $sum.repo_tests = if ($r) { $r.Line.Trim() } else { 'n/a' }
  $sum.repo_failed = @(Get-Content $ref | Select-String '^\s*(Failed tests|Tests in error)' -Context 0,6 | Out-String).Count
}

# --- Jaguar 1 ---
$cls = "$Dir\target\classes"; $tcls = "$Dir\target\test-classes"
if ((Test-Path $cls) -and (Test-Path $tcls)) {
  $tests = Get-ChildItem $tcls -Recurse -Filter '*Test.class' | Where-Object { $_.Name -notmatch '\$' } |
           ForEach-Object { $_.FullName.Substring($tcls.Length+1).Replace('\','.').Replace('/','.') -replace '\.class$','' }
  $tests | Set-Content "$Out\testListFile.txt"
  cmd /c "mvn -q dependency:build-classpath -Dmdep.outputFile=`"$Out\cp.txt`" > `"$Out\cp.log`" 2>&1"
  $dep = if (Test-Path "$Out\cp.txt") { Get-Content "$Out\cp.txt" -Raw } else { '' }
  $cp = "$cls;$tcls;$JagJar;$Agent;$dep"
  $jlog = "$Out\jaguar.log"
  $argl = "-javaagent:`"$Agent`"=output=tcpserver -cp `"$cp`" br.usp.each.saeg.jaguar.core.cli.JaguarRunner --outputType F --output control-flow --logLevel INFO --projectDir `"$Dir`" --classesDir `"$cls`" --testsDir `"$tcls`" --testsListFile `"$Out\testListFile.txt`""
  $j = Start-Process java -ArgumentList $argl -PassThru -WindowStyle Hidden -RedirectStandardOutput $jlog -RedirectStandardError "$Out\jaguar.err"
  if (-not $j.WaitForExit($JaguarTimeoutMin*60000)) { taskkill /F /T /PID $j.Id | Out-Null; $sum.jaguar = 'TIMEOUT' }
  else {
    Copy-Item "$Dir\.jaguar\control-flow.xml" "$Out\control-flow.xml" -Force -ErrorAction SilentlyContinue; $sum.jaguar = if (Test-Path "$Out\control-flow.xml") { 'OK' } else { "FALHOU (exit $($j.ExitCode))" } }
} else { $sum.jaguar = 'SEM target/classes (build falhou)' }

# Jaguar vs developer-patch: melhor posicao (rank) de uma linha de classe alterada pelo patch
if (Test-Path "$Out\control-flow.xml") {
  $patched = Select-String -Path "$Out\developer-patch.diff" -Pattern '^\+\+\+ b/(.+)$' | % { $_.Matches[0].Groups[1].Value }
  $sum.patched_files = ($patched -join ';')
  $x = [xml](Get-Content "$Out\control-flow.xml" -Raw)
  $rq = @($x.FlatFaultClassification.requirements | Sort-Object { [double]$_.'suspicious-value' } -Descending)
  $sum.jaguar_requirements = $rq.Count
  $pc = @($patched | % { ($_ -replace '^.*src/(main|test)/java/','' -replace '\.java$','').Replace('/','.') })
  $rank = 0; $best = $null
  foreach ($r in $rq) { $rank++; if ($pc -contains $r.name) { $best = $rank; break } }
  $sum.jaguar_best_rank_patched = $best
  $sum.jaguar_top3 = (($rq | Select-Object -First 3 | % { "$($_.name):$($_.location)=$($_.'suspicious-value')" }) -join ' | ')
}
# Maven vs repositorio: testes que falharam em ambos
if (Test-Path $ref) {
  $refFail = @(Get-Content $ref | Select-String '^\s*([\w.$]+)\((.+)\)\s*$|^([\w.$]+)#([\w]+)' | Out-Null)
}$sum.maven_failed_count = $failMvn.Count
$sum | ConvertTo-Json | Set-Content "$Out\summary.json" -Encoding utf8
$sum | ConvertTo-Json -Compress


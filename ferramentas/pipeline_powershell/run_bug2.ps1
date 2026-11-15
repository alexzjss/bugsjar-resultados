# run_bug2.ps1 -Project camel -Branch origin/bugs-dot-jar_CAMEL-3395_8433e6db -Work E:\work\w0
# Pipeline por bug: worktree descartavel -> Maven (perfil moderno, fallback legado) -> Jaguar 1 nos modulos com testes falhando -> summary.json
param([Parameter(Mandatory)][string]$Project, [Parameter(Mandatory)][string]$Branch, [string]$Work = 'E:\work\w0',
      [int]$MvnTimeoutMin = 30, [int]$JaguarTimeoutMin = 40)
$ErrorActionPreference = 'Continue'
$Root  = 'E:\Documentos\GitHub\bugs-dot-jar'; $Tools = "$Root\relatorios_cobertura\_tools"
$JDK8  = 'C:\Program Files\Eclipse Adoptium\jdk-8.0.504.1-hotspot'; $JDK7 = (Get-ChildItem "$Tools\jdks" -Directory | Select-Object -First 1).FullName
$M39   = 'C:\apache-maven'; $M305 = "$Tools\mavens\apache-maven-3.0.5"; $Settings = "$Tools\settings.xml"
$JagJar = "$Tools\jaguar\br.usp.each.saeg.jaguar.core\target\br.usp.each.saeg.jaguar.core-1.0.0-jar-with-dependencies.jar"
$Agent  = "$Tools\jaguar\br.usp.each.saeg.jaguar.plugin\lib\jacocoagent.jar"
$Port = 6300 + [int](($Work -replace '\D','') + '0') / 10   # uma porta TCP por worker (w3 -> 6303)
$name = $Branch -replace '^origin/',''; $Out = "$Root\relatorios_cobertura\$Project\$name"; $Dir = "$Work\$Project"
New-Item -ItemType Directory -Force $Out | Out-Null
$sum = [ordered]@{ project=$Project; branch=$Branch; started=(Get-Date -f s) }
$sw = [Diagnostics.Stopwatch]::StartNew()

# --- worktree descartavel (nao mexe no checkout do submodulo) ---
if (Test-Path $Dir) { Remove-Item $Dir -Recurse -Force -ErrorAction SilentlyContinue; git -C "$Root\$Project" worktree prune }
New-Item -ItemType Directory -Force $Work | Out-Null
git -C "$Root\$Project" worktree add --detach $Dir $Branch 2>&1 | Out-Null
$sum.checkout = (Test-Path "$Dir\.bugs-dot-jar")
if (-not $sum.checkout) { $sum.maven = 'SEM CHECKOUT'; $sum | ConvertTo-Json | Set-Content "$Out\summary.json"; return }

# pom raiz: raiz do repo, ou o primeiro pom em subpasta (ex.: wicket antigo)
$PomDir = $Dir
if (-not (Test-Path "$Dir\pom.xml")) {
  $alt = Get-ChildItem $Dir -Directory | ? { $_.Name -match 'parent' -and (Test-Path "$($_.FullName)\pom.xml") } | Select-Object -First 1
  if (-not $alt) { $alt = Get-ChildItem $Dir -Directory | ? { Test-Path "$($_.FullName)\pom.xml" } | Select-Object -First 1 }
  if ($alt) { $PomDir = $alt.FullName }
}
$sum.pom_dir = $PomDir.Substring($Dir.Length).TrimStart('\')

function Invoke-Mvn($profile, $goalArgs, $log, $timeoutMin) {
  # legado: Maven 3.0.5 roda no JDK 8 (TLS do JDK 7 nao fala com o Central); javac e testes forkados no JDK 7
  if ($profile -eq 'legacy') { $env:JAVA_HOME = $JDK8; $mvn = "$M305\bin\mvn.bat"
    $goalArgs += " -Dmaven.compiler.fork=true -Dmaven.compiler.executable=`"$JDK7\bin\javac.exe`" -Djvm=`"$JDK7\bin\java.exe`"" } else { $env:JAVA_HOME = $JDK8; $mvn = "$M39\bin\mvn.cmd" }
  $p = Start-Process cmd -ArgumentList "/s /c `"`"$mvn`" -s `"$Settings`" -B -fae $goalArgs > `"$log`" 2>&1`"" -WorkingDirectory $PomDir -PassThru -WindowStyle Hidden
  if (-not $p.WaitForExit($timeoutMin*60000)) { taskkill /F /T /PID $p.Id | Out-Null; return 'TIMEOUT' }
  return 'DONE'
}
function Get-Reports { Get-ChildItem $Dir -Recurse -Filter 'TEST-*.xml' -ErrorAction SilentlyContinue | ? { $_.FullName -match '\\target\\surefire-reports\\' } }
$testArgs = 'test dependency:build-classpath -Dmdep.outputFile=target/jaguar-cp.txt -Dmaven.test.failure.ignore=true -Drat.skip=true -Dcheckstyle.skip=true -Djacoco.skip=true -DargLine='

# --- Maven: moderno; se nao executou testes, legado ---
$sum.profile = 'modern'; $st = Invoke-Mvn 'modern' $testArgs "$Out\maven.log" $MvnTimeoutMin
if (@(Get-Reports).Count -eq 0 -and $st -ne 'TIMEOUT') {
  Copy-Item "$Out\maven.log" "$Out\maven_modern.log" -Force
  Get-ChildItem $Dir -Recurse -Directory -Filter target -ErrorAction SilentlyContinue | % { Remove-Item $_.FullName -Recurse -Force -ErrorAction SilentlyContinue }
  $sum.profile = 'legacy'; $st = Invoke-Mvn 'legacy' $testArgs "$Out\maven.log" $MvnTimeoutMin
}
$t = Get-Content "$Out\maven.log" -ErrorAction SilentlyContinue
$sum.maven = if ($st -eq 'TIMEOUT') { 'TIMEOUT' } elseif ($t -match 'BUILD SUCCESS') { 'BUILD SUCCESS' } elseif ($t -match 'BUILD FAILURE') { 'BUILD FAILURE' } else { 'UNKNOWN' }
$reports = @(Get-Reports); $tot = 0; $fl = 0; $er = 0; $sk = 0; $failMods = @{}; $failTests = @()
foreach ($r in $reports) { $x = [xml](Get-Content $r.FullName -Raw -ErrorAction SilentlyContinue); if (-not $x) { continue }
  $tot += [int]$x.testsuite.tests; $fl += [int]$x.testsuite.failures; $er += [int]$x.testsuite.errors; $sk += [int]$x.testsuite.skipped
  foreach ($tc in $x.testsuite.testcase) { if ($tc.failure -or $tc.error) { $failTests += "$($tc.classname)#$($tc.name)"; $failMods[($r.FullName -replace '\\target\\surefire-reports\\.*$','')] = 1 } } }
$sum.maven_tests = "run=$tot fail=$fl err=$er skip=$sk"; $sum.maven_failed_count = $failTests.Count
$failTests | Sort-Object -Unique | Set-Content "$Out\maven_failed_tests.txt"
$ref = "$Dir\.bugs-dot-jar\test-results.txt"
if (Test-Path $ref) { Copy-Item $ref "$Out\repo_test-results.txt" -Force; Copy-Item "$Dir\.bugs-dot-jar\developer-patch.diff" "$Out\developer-patch.diff" -Force -ErrorAction SilentlyContinue
  $r = Get-Content $ref | Select-String 'Tests run:.*Fail' | Select-Object -Last 1; $sum.repo_tests = if ($r) { $r.Line.Trim() } else { 'n/a' } }

# --- Jaguar 1: modulos com testes falhando (fallback: modulo do patch) ---
$mods = @($failMods.Keys)
$patchedFiles = @(); $ranges = @(); $cur = $null
if (Test-Path "$Out\developer-patch.diff") { foreach ($ln in Get-Content "$Out\developer-patch.diff") {
  if ($ln -match '^\+\+\+ b/(.+)$') { $cur = $Matches[1]; if ($cur -match 'src/main/java') { $patchedFiles += $cur } else { $cur = $null } }
  elseif ($cur -and $ln -match '^@@ -(\d+)(?:,(\d+))? ') { $a = [int]$Matches[1]; $len = if ($Matches[2]) { [int]$Matches[2] } else { 1 }
    $ranges += [pscustomobject]@{ cls = ($cur -replace '^.*src/main/java/','' -replace '\.java$','').Replace('/','.'); a = $a; b = $a + $len } } } }
$sum.patched_files = ($patchedFiles -join ';')
if (-not $mods) { $mods = @(Get-ChildItem $Dir -Recurse -Directory -Filter 'test-classes' | ? { $_.FullName -match '\\target\\test-classes$' } | % { $_.FullName -replace '\\target\\test-classes$','' } | Select-Object -First 1) }
$sum.jaguar_modules = ($mods | % { $_.Substring([Math]::Min($Dir.Length+1,$_.Length)) }) -join ';'
$jsw = [Diagnostics.Stopwatch]::StartNew(); $anyOk = $false; $statuses = @(); $i = 0
foreach ($m in $mods) { $i++
  $cls = "$m\target\classes"; $tcls = "$m\target\test-classes"
  if (-not ((Test-Path $cls) -and (Test-Path $tcls))) { $statuses += "sem-classes"; continue }
  $tests = Get-ChildItem $tcls -Recurse -Filter '*Test.class' | ? { $_.Name -notmatch '\$' } | % { ($_.FullName.Substring($tcls.Length+1) -replace '\.class$','').Replace('\','.') }
  $lst = "$Out\testListFile_$i.txt"; $tests | Set-Content $lst
  $dep = if (Test-Path "$m\target\jaguar-cp.txt") { Get-Content "$m\target\jaguar-cp.txt" -Raw } else { '' }
  $sib = (Get-ChildItem $Dir -Recurse -Directory -Filter classes -ErrorAction SilentlyContinue | ? { $_.FullName -match '\\target\\classes$' -and $_.FullName -ne $cls } | % { $_.FullName }) -join ';'
  $cp = "$cls;$tcls;$JagJar;$Agent;$dep;$sib"; $oname = "control-flow-$i"
  $left = [Math]::Max(1, $JaguarTimeoutMin - [int]$jsw.Elapsed.TotalMinutes)
  $j = Start-Process "$JDK8\bin\java.exe" -ArgumentList "-Djaguar.port=$Port -javaagent:`"$Agent`"=output=tcpserver,port=$Port -cp `"$cp`" br.usp.each.saeg.jaguar.core.cli.JaguarRunner --outputType F --output $oname --logLevel INFO --projectDir `"$m`" --classesDir `"$cls`" --testsDir `"$tcls`" --testsListFile `"$lst`"" -PassThru -WindowStyle Hidden -RedirectStandardOutput "$Out\jaguar_$i.log" -RedirectStandardError "$Out\jaguar_$i.err"
  if (-not $j.WaitForExit($left*60000)) { taskkill /F /T /PID $j.Id | Out-Null; $statuses += 'TIMEOUT'; continue }
  Copy-Item "$m\.jaguar\$oname.xml" "$Out\$oname.xml" -Force -ErrorAction SilentlyContinue
  if (Test-Path "$Out\$oname.xml") { $statuses += 'OK'; $anyOk = $true } else { $statuses += "FALHOU(exit $($j.ExitCode))" }
}
$sum.jaguar = if ($anyOk) { 'OK' } elseif ($statuses) { $statuses -join ',' } else { 'SEM MODULO' }; $sum.jaguar_status_por_modulo = $statuses -join ','
# ranking: linha exata do patch dentro do(s) XML(s)
if ($anyOk -and $ranges) {
  $all = New-Object System.Collections.Generic.List[object]
  foreach ($f in Get-ChildItem $Out -Filter 'control-flow-*.xml') { $rd = [Xml.XmlReader]::Create($f.FullName)
    while ($rd.Read()) { if ($rd.NodeType -eq 'Element' -and $rd.Name -eq 'requirements') { $all.Add([pscustomobject]@{ n=$rd.GetAttribute('name'); l=[int]$rd.GetAttribute('location'); s=[double]$rd.GetAttribute('suspicious-value') }) } }
    $rd.Close() }
  $sorted = $all | Sort-Object s -Descending; $sum.jaguar_requirements = $all.Count
  $sum.jaguar_top3 = (($sorted | Select-Object -First 3 | % { "$($_.n):$($_.l)=$($_.s)" }) -join ' | ')
  $hit = $null; $k = 0
  foreach ($r in $sorted) { $k++; foreach ($rg in $ranges) { if ($r.n -eq $rg.cls -and $r.l -ge $rg.a -and $r.l -le $rg.b) { $hit = $k; break } }; if ($hit) { break } }
  $sum.jaguar_best_line_rank = $hit
}
$sum.minutes = [int]$sw.Elapsed.TotalMinutes; $sum.finished = (Get-Date -f s)
$sum | ConvertTo-Json | Set-Content "$Out\summary.json" -Encoding utf8
# limpeza do worktree descartavel
Set-Location $Root
Remove-Item $Dir -Recurse -Force -ErrorAction SilentlyContinue; git -C "$Root\$Project" worktree prune
$sum | ConvertTo-Json -Compress

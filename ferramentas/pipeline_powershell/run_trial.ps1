# run_trial.ps1 [-Workers 6] [-PerProject 7] [-StopLaunchMin 40]
# Bateria curta: N workers, amostra espalhada por projeto, cada bug em worktree proprio. Reivindica itens por arquivo (atomico).
param([int]$Workers = 6, [int]$PerProject = 7, [int]$StopLaunchMin = 40, [string]$WorkerId = '',
      [string[]]$Projects = @('accumulo','camel','flink','jackrabbit-oak','logging-log4j2','maven','wicket'))
$Root = 'E:\Documentos\GitHub\bugs-dot-jar'; $Tools = "$Root\relatorios_cobertura\_tools"; $Claims = "$Tools\claims"
if ($WorkerId -eq '') {   # launcher
  New-Item -ItemType Directory -Force $Claims | Out-Null
  $start = Get-Date -f s; Set-Content "$Tools\trial_start.txt" $start
  for ($i = 0; $i -lt $Workers; $i++) {
    Start-Process powershell -WindowStyle Hidden -ArgumentList "-NoProfile -File `"$Tools\run_trial.ps1`" -Workers $Workers -PerProject $PerProject -StopLaunchMin $StopLaunchMin -WorkerId w$i" `
      -RedirectStandardOutput "$Tools\trial_w$i.out" -RedirectStandardError "$Tools\trial_w$i.err" }
  "launched $Workers workers at $start"; return
}
# worker
$t0 = Get-Date
$q = @{}
foreach ($p in $Projects) {
  $br = @(git -C "$Root\$p" branch -r | % { $_.Trim() } | ? { $_ -match '^origin/bugs-dot-jar_' } | Sort-Object)
  $n = [Math]::Min($PerProject, $br.Count); $q[$p] = @(0..($n-1) | % { $br[[int](($_ + 0.5) * $br.Count / $n)] })
}
$items = @(); for ($k = 0; $k -lt $PerProject; $k++) { foreach ($p in $Projects) { if ($k -lt $q[$p].Count) { $items += ,@($p, $q[$p][$k]) } } }
foreach ($it in $items) {
  if (((Get-Date) - $t0).TotalMinutes -ge $StopLaunchMin) { break }
  $p = $it[0]; $b = $it[1]; $name = $b -replace '^origin/',''
  try { New-Item -ItemType File -Path "$Claims\${p}__$name" -ErrorAction Stop | Out-Null } catch { continue }   # ja reivindicado
  "$(Get-Date -f s) [$WorkerId] START $p $name" | Add-Content "$Tools\trial.log"
  $r = powershell -NoProfile -File "$Tools\run_bug2.ps1" -Project $p -Branch $b -Work "E:\work\$WorkerId" -MvnTimeoutMin 20 -JaguarTimeoutMin 15 2>&1 | Select-Object -Last 1
  "$(Get-Date -f s) [$WorkerId] END   $r" | Add-Content "$Tools\trial.log"
}
"$(Get-Date -f s) [$WorkerId] FIM" | Add-Content "$Tools\trial.log"

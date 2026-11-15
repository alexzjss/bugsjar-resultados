# Executa run_bug.ps1 em fila alternando projetos; retomavel (pula bugs com summary.json); para ao estourar o orcamento.
param([double]$BudgetHours = 18, [string[]]$Projects = @('commons-math','logging-log4j2','wicket','camel'))
$Root  = 'E:\Documentos\GitHub\bugs-dot-jar'
$Tools = "$Root\relatorios_cobertura\_tools"
$sw = [Diagnostics.Stopwatch]::StartNew()
$queues = @{}
foreach ($p in $Projects) {
  $queues[$p] = @(git -C "$Root\$p" branch -r | ForEach-Object { $_.Trim() } | Where-Object { $_ -match '^origin/bugs-dot-jar_' } | Sort-Object)
}
$idx = @{}; $Projects | % { $idx[$_] = 0 }
$log = "$Root\relatorios_cobertura\batch.log"
while ($sw.Elapsed.TotalHours -lt $BudgetHours) {
  $any = $false
  foreach ($p in $Projects) {
    if ($sw.Elapsed.TotalHours -ge $BudgetHours) { break }
    while ($idx[$p] -lt $queues[$p].Count) {
      $b = $queues[$p][$idx[$p]]; $idx[$p]++
      $name = $b -replace '^origin/',''
      if (Test-Path "$Root\relatorios_cobertura\$p\$name\summary.json") { continue }
      $any = $true
      "$(Get-Date -f s) START $p $name (elapsed $([int]$sw.Elapsed.TotalMinutes) min)" | Add-Content $log
      $r = powershell -NoProfile -File "$Tools\run_bug.ps1" -Project $p -Branch $b 2>&1 | Select-Object -Last 1
      "$(Get-Date -f s) END   $r" | Add-Content $log
      break
    }
  }
  if (-not $any) { break }
}
"$(Get-Date -f s) FIM batch ($([int]$sw.Elapsed.TotalMinutes) min)" | Add-Content $log

# Gera relatorios_cobertura\RELATORIO.md a partir dos summary.json
$Root = 'E:\Documentos\GitHub\bugs-dot-jar\relatorios_cobertura'
$rows = Get-ChildItem $Root -Recurse -Filter summary.json | % { Get-Content $_.FullName -Raw | ConvertFrom-Json }
$md = @("# Relatorio Maven x Jaguar x repositorio (bugs.jar)", "", "Gerado em $(Get-Date -f s). Bugs analisados: $($rows.Count)", "",
        "## Resumo por projeto", "", "| Projeto | Bugs | Maven OK | Maven falhou | Timeout | Jaguar OK | Jaguar sem build |", "|---|---|---|---|---|---|---|")
foreach ($g in ($rows | Group-Object project)) { $x = $g.Group
  $md += "| $($g.Name) | $($x.Count) | $(@($x|?{$_.maven -eq 'BUILD SUCCESS'}).Count) | $(@($x|?{$_.maven -eq 'BUILD FAILURE'}).Count) | $(@($x|?{$_.maven -eq 'TIMEOUT'}).Count) | $(@($x|?{$_.jaguar -eq 'OK'}).Count) | $(@($x|?{$_.jaguar -like 'SEM*'}).Count) |" }
$rk = @($rows | ?{ $_.jaguar_best_rank_patched } | % { [int]$_.jaguar_best_rank_patched })
if ($rk.Count) {
  $md += "", "## Jaguar: posicao da primeira linha de classe alterada pelo patch ($($rk.Count) bugs)", "",
         "- Top-1: $(@($rk|?{$_ -le 1}).Count) | Top-5: $(@($rk|?{$_ -le 5}).Count) | Top-10: $(@($rk|?{$_ -le 10}).Count) | Top-100: $(@($rk|?{$_ -le 100}).Count)",
         "- Mediana: $(($rk | Sort-Object)[[int]($rk.Count/2)])", "", "| Bug | Rank | Linhas ranqueadas | Maven | Testes Maven | Testes repo |", "|---|---|---|---|---|---|"
  foreach ($r in ($rows | ?{ $_.jaguar_best_rank_patched } | Sort-Object project, branch)) {
    $md += "| $($r.branch -replace '^origin/bugs-dot-jar_','') | $($r.jaguar_best_rank_patched) | $($r.jaguar_requirements) | $($r.maven) | $($r.maven_tests) | $($r.repo_tests) |" } }
$md += "", "## Builds Maven que falharam", "", "| Projeto | Bug | Causa provavel |", "|---|---|---|"
foreach ($r in ($rows | ?{ $_.maven -ne 'BUILD SUCCESS' } | Sort-Object project, branch)) {
  $log = "$Root\$($r.project)\$($r.branch -replace '^origin/','')\maven.log"
  $e = if (Test-Path $log) { (Select-String $log -Pattern '\[ERROR\]\s+\S' | Select-Object -First 1).Line } else { '' }
  if ($e.Length -gt 120) { $e = $e.Substring(0,120) }
  $md += "| $($r.project) | $($r.branch -replace '^origin/bugs-dot-jar_','') | $($e -replace '\|','/') |" }
$md | Set-Content "$Root\RELATORIO.md" -Encoding utf8
"$Root\RELATORIO.md"

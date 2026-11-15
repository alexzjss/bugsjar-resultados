# Gera LISTAGEM.md: por bug, Maven x Jaguar x patch do repositorio (somente leitura)
$Root = 'E:\Documentos\GitHub\bugs-dot-jar\relatorios_cobertura'
$rows = Get-ChildItem $Root -Recurse -Filter summary.json | % { $o = Get-Content $_.FullName -Raw | ConvertFrom-Json; $o | Add-Member dir $_.DirectoryName -PassThru }
$md = @("# Listagem por bug (Maven x Jaguar x patch do repositorio)", "", "Gerado em $(Get-Date -f s). Total de bugs executados: $($rows.Count).", "")
$md += "## Resumo por projeto", "", "| Projeto | Bugs | Maven compilou/testou | Jaguar gerou ranking |", "|---|---|---|---|"
foreach ($g in ($rows | Group-Object project)) { $md += "| $($g.Name) | $($g.Count) | $(@($g.Group|?{$_.maven -eq 'BUILD SUCCESS'}).Count) | $(@($g.Group|?{$_.jaguar -eq 'OK'}).Count) |" }
$md += "", "## commons-math: detalhe por bug", ""

function Get-Rank($xmlPath, $patchFiles, $ranges) {
  $list = New-Object System.Collections.Generic.List[object]
  $rd = [Xml.XmlReader]::Create($xmlPath)
  while ($rd.Read()) { if ($rd.NodeType -eq 'Element' -and $rd.Name -eq 'requirements') {
      $list.Add([pscustomobject]@{ n = $rd.GetAttribute('name'); l = [int]$rd.GetAttribute('location'); s = [double]$rd.GetAttribute('suspicious-value') }) } }
  $rd.Close()
  $sorted = $list | Sort-Object s -Descending
  $top = $sorted | Select-Object -First 3 | % { "$($_.n -replace '^org\.apache\.commons\.math3\.','').$($_.l) ($($_.s.ToString('0.00')))" }
  $hit = $null; $i = 0
  foreach ($r in $sorted) { $i++
    foreach ($rg in $ranges) { if ($r.n -eq $rg.cls -and $r.l -ge $rg.a -and $r.l -le $rg.b) { $hit = $i; break } }
    if ($hit) { break } }
  [pscustomobject]@{ top = ($top -join '; '); hit = $hit; total = $list.Count; ties = if ($hit) { @($sorted | ? { $_.s -ge $sorted[$hit-1].s }).Count } else { $null } }
}

foreach ($r in ($rows | ? { $_.project -eq 'commons-math' } | Sort-Object branch)) {
  $id = $r.branch -replace '^origin/bugs-dot-jar_',''
  $d = $r.dir
  $failed = if (Test-Path "$d\maven_failed_tests.txt") { @(Get-Content "$d\maven_failed_tests.txt" | % { ($_ -replace '^org\.apache\.commons\.math3\.','') }) } else { @() }
  # patch: arquivo e faixas de linhas (lado antigo @@ -a,b)
  $ranges = @(); $files = @(); $cur = $null
  if (Test-Path "$d\developer-patch.diff") {
    foreach ($ln in Get-Content "$d\developer-patch.diff") {
      if ($ln -match '^\+\+\+ b/(.+)$') { $cur = $Matches[1]; if ($cur -match 'src/main') { $files += $cur } else { $cur = $null } }
      elseif ($cur -and $ln -match '^@@ -(\d+)(?:,(\d+))? ') { $a = [int]$Matches[1]; $len = if ($Matches[2]) { [int]$Matches[2] } else { 1 }
        $cls = ($cur -replace '^.*src/main/java/','' -replace '\.java$','').Replace('/','.')
        $ranges += [pscustomobject]@{ cls = $cls; a = $a; b = $a + $len } } } }
  $jag = $null
  if ($r.jaguar -eq 'OK' -and (Test-Path "$d\control-flow.xml")) { $jag = Get-Rank "$d\control-flow.xml" $files $ranges }
  $md += "### $id", ""
  $md += "- **Maven:** $($r.maven) | $($r.maven_tests) | repo: $($r.repo_tests)"
  $md += "- **Testes que falharam no Maven:** $(if ($failed) { $failed -join '; ' } else { 'nenhum' })"
  $md += "- **Patch do desenvolvedor (causa do bug):** $(if ($files) { ($files | % { $_ -replace '^.*src/main/java/org/apache/commons/math3/','' }) -join ', ' } else { 'n/a' }) | linhas: $(($ranges | % { "$($_.a)-$($_.b)" }) -join ', ')"
  if ($jag) { $md += "- **Jaguar (Tarantula) top 3 linhas:** $($jag.top)"
              $md += "- **Jaguar x patch:** $(if ($jag.hit) { "1a linha do patch na posicao $($jag.hit) de $($jag.total) (empatadas no mesmo score: $($jag.ties))" } else { 'nenhuma linha do patch ranqueada' })" }
  else { $md += "- **Jaguar:** $($r.jaguar)" }
  $md += ""
}
$md | Set-Content "$Root\LISTAGEM.md" -Encoding utf8
"$Root\LISTAGEM.md"

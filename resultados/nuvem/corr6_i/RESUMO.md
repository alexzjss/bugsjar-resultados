# corr6_i (fork / matriz de cobertura): WICKET-172 e WICKET-208

Dados completos em `resultados/nuvem/j2fork_corr6_i/` (a rodada gravou primeiro em `corr6_i/`; a pasta foi renomeada para `j2fork_corr6_i`, que é o glob que `validar_formatos.py` lê).

| bug | fork | matriz (testes x colunas) | Jaguar 2 / Jaguar 1 / Maven (validacao_formatos.csv) |
|---|---|---|---|
| WICKET-172_99e22ce4 | **válido** | 484 x 24250, consistente | válidos (J2 7425, J1 12549), Maven ok |
| WICKET-208_b224bad8 | **válido** | 470 x 24591, consistente | J2/J1 `nao_rodou` e Maven `falha_build` na base (fora do alvo do lote) |

Causa: as correções da rodada corr5 (pom agregador na raiz sem pom, javac 7 como fallback) já estavam em `ajustes_bug.sh`. As matrizes de `corr5_*_fork` ficaram em pastas sem prefixo `j2fork_`, que o validador não enxerga; refazer com a saída `j2fork_*` resolveu. Nenhuma alteração de script foi necessária (WICKET-208 passou pela tentativa 3, mvn + javac 7).

Alterações de código de teste: nenhuma (só o pom agregador de build criado na raiz, registrado em `alteracoes.txt`).
Observação: o `result.json` do WICKET-208 nesta rodada tem Maven `ok` (470 testes, 57 falhas, 1 erro, ref reproduzida), mas J1/J2 desse bug continuam sem rodar.

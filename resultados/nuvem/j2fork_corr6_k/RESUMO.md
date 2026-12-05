# corr6_k: fork (matriz de cobertura) de WICKET-428_d906576c e WICKET-442_246d53c5

Saída em `resultados/nuvem/j2fork_corr6_k/` (o `rodar_lote_j2fork.sh` grava em `resultados/nuvem/<lote>`; a pasta foi renomeada para `j2fork_` para o validador enxergá-la).

| bug | fork (linhas × colunas) | Jaguar 2 CSV | Maven (testes/falhas) |
|---|---|---|---|
| WICKET-428_d906576c | **válido** 498 × 26064 (consistente) | ok, 7210 linhas | ok 498/55 |
| WICKET-442_246d53c5 | **válido** 499 × 26183 (consistente) | ok, 7889 linhas | ok 499/57 |

## Causa e correção
Os dois já tinham matriz válida em `resultados/nuvem/corr5_b_fork/` (correções do `ajustes_bug.sh`: `relativePath` do `wicket-threadtest`), mas essa pasta não é varrida pelo
`validar_formatos.py` (só `jaguar_*` e `j2fork_*`), então o fork continuava "sem_matriz". Nenhuma correção nova foi preciso; só rodar de novo com a pasta no padrão (`rodar_lote_j2fork.sh corr6_k 1`, 75–90 s por bug).
`validar_formatos.py` agora marca `fork_valido=sim` nos dois. Colunas Maven/Jaguar 1/Jaguar 2 do CSV continuam "falha_build/nao_rodou" porque os resultados válidos delas estão em `corr5_b`, `corr5_b_maven` (fora do padrão varrido); Maven e Jaguar 1 não foram tocados aqui (Jaguar 1: ok 13251 e 13344 requisitos em `corr5_b`).

## Alterou código de teste?
Não. Só poms do checkout de trabalho (relativePath), registrado em `alteracoes.txt` de cada bug.

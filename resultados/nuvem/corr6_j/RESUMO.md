# corr6_j: fork (matriz) de WICKET-294 e WICKET-428_4a6a573b

Dados completos em `resultados/nuvem/j2fork_corr6_j/` (saída de `rodar_lote_j2fork.sh corr6_j 1`, renomeada de `corr6_j` para `j2fork_corr6_j` para o
`validar_formatos.py` enxergá-la, como em `j2fork_corr5_*`).

| bug | Maven | fork (matriz) | Jaguar 2 | Jaguar 1 |
|---|---|---|---|---|
| WICKET-294_5c592d85 | ok 498 testes / 55 falhas | **válida** 498 × 26575, consistente | ok (corr5_b: 7121 linhas) | ok (corr5_b: 13058) |
| WICKET-428_4a6a573b | ok 497 testes / 55 falhas | **válida** 497 × 26062, consistente | ok (corr5_b: 7187 linhas) | ok (corr5_b: 13212) |

## Causa
A correção já existia em `ajustes_bug.sh` (corr5_b: `relativePath` do pai `wicket-jdk15` em `testing/wicket-threadtest/pom.xml`) e a matriz já tinha sido
gerada em `corr5_b_fork/`, mas essa pasta não é varrida por `validar_formatos.py` (só `jaguar_*`, `j2fork_*`), então o CSV de validação seguia
com `sem_matriz`/`falha_build`. Nenhuma correção nova foi necessária: reexecutei o lote e a matriz saiu válida de novo (`validar_formatos.py`: fork `sim`).

## Observação
No `validacao_formatos.csv` regenerado, as colunas Maven/Jaguar 2/Jaguar 1 desses dois bugs ainda aparecem como falha/`nao_rodou` porque os resultados
vêm de `corr5_b`, `corr5_b_maven` e `corr5_b_fork` (não varridos pelo validador); os RESUMO.md de `corr5_b*` mostram todos `ok`. Não commitei o CSV.

## Alterou código de teste?
**Não.** Só o `relativePath` de um pom de build (registrado em `alteracoes.txt`).

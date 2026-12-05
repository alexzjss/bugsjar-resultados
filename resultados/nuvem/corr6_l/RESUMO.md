# corr6_l: fork (matriz) de WICKET-1619 e WICKET-2033

Resultado: **os 2 bugs já estão válidos nas quatro ferramentas; nenhuma execução nova foi necessária.**

A linha antiga de `dados/validacao_formatos.csv` (fork `sem_matriz`) era anterior à rodada `corr5_e`. Essa rodada já gerou a matriz
(`resultados/nuvem/corr5_e_fork/` e `resultados/nuvem/j2fork_c98/`, `matriz: ok`, `jaguar2/coverageMatrix.txt.gz` + `.colunas.txt.gz` + `.testes.txt`).
Rodei `python3 ferramentas/consolidacao/validar_formatos.py` na branch atual (sem commitar o CSV de validação):

| bug | Maven | Jaguar 2 | Jaguar 1 | fork (linhas × colunas) |
|---|---|---|---|---|
| WICKET-1619_b154d12f | ok | válido (6855) | válido (17272) | válido, 722 × 31040 (`j2fork_c98`) |
| WICKET-2033_420ac965 | ok | válido (5010) | válido (18109) | válido, 792 × 32237 (`j2fork_c98`) |

## Causa
Só o CSV de validação da base estava defasado. As tentativas antigas `j2fork_f19`/`j2fork_f02` terminaram em `falha_build`; as corrigidas (`corr5_e_fork`, `j2fork_c98`) estão `ok`.

## Correções e código de teste
Nenhuma mudança em scripts nem em código de teste. Nada foi rodado, nada em `resultados/` foi alterado fora desta pasta.

Observação (Maven): em `corr5_e_maven` os dois bugs têm testes ausentes/extras em relação à referência (nomes de teste sem classe), mas o `status` é `ok`.

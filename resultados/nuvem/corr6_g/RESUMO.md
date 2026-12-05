# corr6_g: fork (matriz) de FLINK-2658 e WICKET-16_3431e60d

**Nada precisou ser rodado nem corrigido.** O lote foi gerado a partir de um `dados/validacao_formatos.csv` anterior à mescla da branch `corr5-corr5_e`.
Essa branch já trouxe, em `resultados/nuvem/j2fork_c98/` e `jaguar_c98/` (cópias de `corr5_e_fork/` e `corr5_e/`), a matriz do fork, o CSV do Jaguar 2 e o XML do Jaguar 1 desses dois bugs.
Rodei `ferramentas/consolidacao/validar_formatos.py` na branch atual (`corr6-corr6_g`, a partir de `claude/funny-wright-dse601`): ambos os bugs são válidos nas quatro ferramentas.

| bug | Maven | Jaguar 2 (linhas CSV) | Jaguar 1 (requisitos) | fork (linhas × colunas) | pasta |
|---|---|---|---|---|---|
| FLINK-2658_ce68cbd9 | ok | válido (159) | válido (330) | válido (125 × 676) | `j2fork_c98`, `jaguar_c98` |
| WICKET-16_3431e60d | ok | válido (7392) | válido (12062) | válido (475 × 23191) | `j2fork_c98`, `jaguar_c98` |

## Causas das falhas antigas (já corrigidas em corr5_e, detalhes em `resultados/nuvem/corr5_e/RESUMO.md`)
- FLINK-2658: válido sem mudança de script (falha antiga era de rodada anterior).
- WICKET-16: sem `pom.xml` na raiz (pom agregador em `ajustes_bug.sh`), compiler-plugin 2.0.2 ignorava o javac 7 (fixado 3.1 + fallback com "Compilation failure"), e `NønÅsciiPäge.java` exige `LC_ALL=C.UTF-8`.

## Alterou código de teste?
Não. Nenhuma alteração de scripts ou dados nesta frente além deste resumo; `dados/validacao_formatos.csv` não foi commitado.

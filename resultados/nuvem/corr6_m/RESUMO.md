# corr6_m: fork (matriz de cobertura), wicket

Saída dos bugs em `resultados/nuvem/j2fork_corr6_m/` (comando: `rodar_lote_j2fork.sh corr6_m 1`, sem alterar scripts; a pasta foi renomeada de `corr6_m` para `j2fork_corr6_m` para o validador a enxergar).

| bug | fork (matriz) | linhas x colunas | Jaguar 2 | Maven/Jaguar 1 |
|---|---|---|---|---|
| WICKET-2202_24ac1a35 | válido | 794 x 32286 | continua válido (6376 itens, jaguar_c98) | continuam válidos |
| WICKET-2334_96330447 | válido | 3 x 385 | válido neste lote (2 linhas no csv); a validação ainda lê Maven/Jaguar 1/Jaguar 2 como "nao_rodou" porque os resultados dessas ferramentas estão em `corr5_b*` (fora de `jaguar_*`/`j2fork_*`) | não tratado neste lote |

Causa do estado anterior: os arquivos já corrigidos em `ajustes_bug.sh` (pom agregador, compiler-plugin, ecj tolerante no wicket-devutils) já bastavam; os resultados da `corr5_*_fork` existiam, mas em pastas que o validador não lê. Rodar de novo em `j2fork_*` resolveu.
Código de teste alterado: não. Alteração na cópia de trabalho do WICKET-2334 (já existente): wicket-devutils/pom.xml compila com ecj tolerante (ver `alteracoes.txt`).

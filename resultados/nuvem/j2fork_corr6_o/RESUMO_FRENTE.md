# corr6_o: fork (matriz de cobertura), wicket

Saída em `resultados/nuvem/j2fork_corr6_o/` (o script grava em `resultados/nuvem/<lote>`; a pasta foi renomeada com `git mv` para `j2fork_corr6_o`, que é onde `validar_formatos.py` procura).

| bug | Maven | Jaguar 2 | fork (matriz) | matriz (linhas x colunas) | alterou teste? |
|---|---|---|---|---|---|
| WICKET-2993_0b4f78cc | ok | ok | **válido** | 901 x 23319 | não |
| WICKET-3065_b293b75c | ok | ok | **válido** | 962 x 23678 | não |
| WICKET-5701_087c0a26 | ok | ok | **válido** | 8 x 853 | não |

Causa original: compiler-plugin 2.0.2 (sem versão no pom) ignorava o javac 7 (2993, 3065) e `WebSocketMessageBroadcastHandler.java`, classe só do patch, não compilava no código com defeito (5701). As correções já estavam em `ajustes_bug.sh` (corr5_b) e `rodar_bug_j2fork.sh` as aplica; nenhuma mudança nova de ferramenta nesta frente.
Alterações no checkout (só poms, ver `alteracoes.txt` de cada bug): versão 3.1 do compiler-plugin; exclusão do fonte `WebSocketMessageBroadcastHandler.java` da compilação. Código de teste intacto.
Jaguar 1: não foi rodado nesta frente (pertence aos lotes corr5_b/jaguar). `validacao_formatos.csv` não foi commitado, como pedido; a coluna Maven/Jaguar dele ainda lê `falha_build` da base antiga.

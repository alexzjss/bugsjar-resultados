# Rodada 4, lote jaguar_w10 (Maven, Jaguar 2 e Jaguar 1)

Lote: `lotes/rodada4/jaguar_w10.txt` (cópia em `lotes/jaguar_w10.txt`), 8 bugs do projeto jackrabbit-oak.
Ambiente: 4 vCPU, 15 GB RAM, JDK 8, javac 7 para fallback, Maven 3.8 para fallback, Maven como usuário `builder`.
Branch: `jaguar-w10`. Saídas completas em `resultados/nuvem/jaguar_w10/jackrabbit-oak/<bug>/`.

## Estado por bug

| bug | módulo | Maven | Jaguar 2 | Jaguar 1 | testes (falhas/erros) | situação |
|---|---|---|---|---|---|---|
| OAK-1081_4ce4e3c9 | oak-jcr | ok | sem_saida | ok | 1300 (0/22) | Jaguar 2 sem saída: OOM na JVM de testes |
| OAK-1096_be44b816 | oak-jcr | ok | sem_saida | ok | 1315 (3/30) | Jaguar 2 sem saída: OOM na JVM de testes |
| OAK-1178_f2bb1a17 | oak-core | ok | ok | ok | 1425 (2/0) | concluído |
| OAK-1216_e403e003 | oak-jcr | ok | sem_saida | ok | 1554 (0/60) | Jaguar 2 sem saída: OOM na JVM de testes; Maven 3974 s |
| OAK-1227_117b0a3d | oak-jcr | ok | sem_saida | ok | 1555 (0/150) | 2ª tentativa; 1ª deu timeout (4112 s > 3600 s) |
| OAK-1348_bc7b7e8c | oak-core | ok | ok | ok | 1559 (2/0) | concluído |
| OAK-1894_35562cce | oak-core | ok | ok | ok | 1809 (1/1) | concluído |
| OAK-2330_408a566e | oak-lucene | ok | ok | ok | 369 (1/0) | concluído |

Resumo: 4 bugs com as três ferramentas `ok` (OAK-1178, OAK-1348, OAK-1894, OAK-2330); 4 bugs com o Jaguar 2 em `sem_saida` (OAK-1081, OAK-1096, OAK-1216, OAK-1227). Todos têm Maven `ok` e Jaguar 1 `ok`.

## Tentativas de correção (limite de 2 por bug)

- **OAK-1227**
  - Tentativa 1 (lote): Maven e Jaguar 2 deram `timeout` (4112 s, limite de 3600 s). Jaguar 1 `ok`. Saída preservada em `jackrabbit-oak/tentativa1_OAK-1227_117b0a3d/`.
  - Tentativa 2 (correção de limite de tempo, `TIMEOUT_S=7200`): Maven `ok` em 3678 s, 1555 testes, 150 erros. Jaguar 2 `sem_saida`. Jaguar 1 `ok`.
  - Causa do `sem_saida` não resolvida (ver abaixo).
- **OAK-1081, OAK-1096, OAK-1216**
  - Diagnóstico nos logs do Maven: `java.lang.OutOfMemoryError` na JVM de testes forkada pelo Surefire 2.22.2 (`GC overhead limit exceeded` em OAK-1081; `Java heap space` em OAK-1216). O argLine do projeto tem `-Xmx512m`, e o agente do Jaguar 2 vai junto nesse argLine.
  - Não tentei nova rodada: o aumento de heap exige mudar a injeção do argLine no `injetar_jaguar2.py`, que não altero na main. Fica como próxima decisão.
  - O Maven do OAK-1081 e do OAK-1096 teve os testes rodando (e Jaguar 1 `ok`), só o Jaguar 2 não gravou.

## Observações

- Em `resultados.csv` há duas linhas para OAK-1227 (tentativa 1 e tentativa 2). Usar a última linha, que corresponde ao `result.json` final.
- Os resultados do Maven desta rodada usam o agente do JaCoCo e uma JVM só (ver `INSTRUCOES_CLAUDE.md`). A comparação oficial continua com o Maven puro em `dados/estado_bugs.csv`.

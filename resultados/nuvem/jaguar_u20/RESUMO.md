# Lote jaguar_u20 - resumo final (Jaguar 2 + Jaguar 1)

Lote original: `lotes/jaguar_u20.txt`, 8 bugs (os que deram `sem_saida` no Jaguar 2 na rodada 3), 3 workers, 4 vCPUs, 15 GB, JDK 8, Maven 3.9.11.

Correção aplicada onde o Jaguar 2 deu `sem_saida` (1 tentativa extra por bug): ASM 9.1 (asm, asm-tree, asm-commons, asm-analysis, asm-util) no bootclasspath da JVM de teste via `JAVA_TOOL_OPTIONS`, só nesse retry (lotes `jaguar_u20_retry1`). Causa observada nos logs: `Error while analyzing ...` (FLINK-2713, FLINK-3684) e `class org.jacoco.core.internal.flow.ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class` (ACCUMULO-2713): ASM antigo do classpath do projeto conflitando com o do JaCoCo.

| projeto | bug | módulo | maven | jaguar2 | jaguar1 | testes | falhas | erros | tentativa |
|---|---|---|---|---|---|--:|--:|--:|---|
| accumulo | bugs-dot-jar_ACCUMULO-2713_6138a80f | core | ok | ok | ok | 635 | 2 | 0 | 2 (ASM 9.1; 1 = sem_saida) |
| flink | bugs-dot-jar_FLINK-2713_63d9800e | flink-staging/flink-streaming/flink-streaming-core | ok | ok | ok | 242 | 0 | 1 | 2 (ASM 9.1; 1 = sem_saida) |
| flink | bugs-dot-jar_FLINK-3011_a402002d | flink-runtime | ok | ok | ok | 892 | 0 | 12 | 1 |
| flink | bugs-dot-jar_FLINK-3189_a5b05566 | flink-clients | ok | ok | ok | 45 | 1 | 0 | 1 |
| flink | bugs-dot-jar_FLINK-3684_e3759a5e | flink-libraries/flink-cep | ok | ok | ok | 15 | 2 | 0 | 2 (ASM 9.1; 1 = sem_saida) |
| jackrabbit-oak | bugs-dot-jar_OAK-2799_3979fa8d | oak-lucene | ok | ok | ok | 453 | 2 | 0 | 1 |
| jackrabbit-oak | bugs-dot-jar_OAK-3769_306a9e00 | oak-lucene | ok | ok | ok | 315 | 0 | 1 | 1 |
| logging-log4j2 | bugs-dot-jar_LOG4J2-742_4b77622b | log4j-core | ok | ok | ok | 673 | 43 | 22 | 1 |

Status final: maven ok 8/8; jaguar2 ok 8/8 (3 deles só após a correção de ASM: FLINK-2713, ACCUMULO-2713, FLINK-3684); jaguar1 ok 8/8.

Detalhes por bug, dados completos em `<projeto>/<bug>/`: `tentativa1_original/` guarda a tentativa original (`sem_saida` no Jaguar 2) quando houve retry; a raiz da pasta tem a tentativa final; `LEIA-ME_tentativas.txt` explica.

Observação: `resultados.csv` e o resumo automático do script foram gerados antes dos retries e mostram `sem_saida` para os 3 bugs corrigidos; este RESUMO.md é a versão final.

Tempo de relógio do lote: 13:00 a 13:15 UTC (~0,25 h) com 3 workers; os retries rodaram depois, em paralelo, cada um ~5 min.

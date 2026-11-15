# lote1 consolidado (Maven puro, nuvem)

888 bugs pendentes com `precisa_maven=True` (os 191 do lote1 original + 697 da extensão pedida pelo usuário).
Rodado em 15/11/2026: sessão principal (pasta `lote1/`, 06:18–11:50 UTC, 4–5 workers) e depois 10 sessões de nuvem
em paralelo (pastas `lote1_f01`…`lote1_f10`, 11:51–13:56 UTC, 4 workers cada). JDK 8 (openjdk 8 do apt), Maven 3.9.11.

| projeto | bugs | ok | falha_build | timeout | testes executados |
|---|---|---|---|---|---|
| accumulo | 61 | 58 | 3 | 0 | 32.876 |
| camel | 96 | 66 | 25 | 5 | 359.788 |
| commons-math | 88 | 86 | 2 | 0 | 292.380 |
| flink | 64 | 26 | 2 | 36 | 154.215 |
| jackrabbit-oak | 199 | 143 | 51 | 5 | 425.625 |
| logging-log4j2 | 62 | 61 | 1 | 0 | 47.139 |
| maven | 39 | 39 | 0 | 0 | 12.634 |
| wicket | 279 | 64 | 215 | 0 | 110.205 |
| **total** | **888** | **543** | **299** | **46** | **1.434.862** |

## Causas das falhas de build

| projeto | causa | bugs |
|---|---|---|
| accumulo | SNAPSHOT inacessível (repository.apache.org) | 2 |
| accumulo | compilação (código antigo x javac 8) | 1 |
| camel | compilação (código antigo x javac 8) | 21 |
| camel | SNAPSHOT inacessível (repository.apache.org) | 3 |
| camel | JaCoCo 0.6.2 aborta a JVM (JDK 8) | 1 |
| commons-math | JaCoCo 0.6.2 aborta a JVM (JDK 8) | 2 |
| flink | SNAPSHOT inacessível (repository.apache.org) | 1 |
| flink | JaCoCo 0.6.2 aborta a JVM (JDK 8) | 1 |
| jackrabbit-oak | SNAPSHOT inacessível (repository.apache.org) | 50 |
| jackrabbit-oak | compilação (código antigo x javac 8) | 1 |
| logging-log4j2 | SNAPSHOT inacessível (repository.apache.org) | 1 |
| wicket | compilação (código antigo x javac 8) | 207 |
| wicket | outro (pom/reactor) | 4 |
| wicket | SNAPSHOT inacessível (repository.apache.org) | 4 |

## Timeouts (25 min)

flink: 36, camel: 5, jackrabbit-oak: 5 — testes lentos (flink-runtime, flink-streaming-core, camel-core, oak), não travados.

## Correções feitas no `ferramentas/nuvem/rodar_bug.sh` durante a rodada

- mantém o `JAVA_TOOL_OPTIONS` do ambiente (proxy + truststore) e usa o JDK 8 sozinho quando instalado;
- `-Drat.ignoreErrors=true -Drat.numUnapprovedLicenses=100000` (o RAT reprovava os arquivos `.bugs-dot-jar/`);
- mata as JVMs forkadas do Surefire depois do `mvn` (no timeout elas ficavam órfãs e estouravam a RAM);
- `-Dclirr.skip=true -Dmaven.yuicompressor.skip=true` (frente f06) e 2ª tentativa com Maven 3.8.8 quando falta plexus-utils (frente f04).

Bugs que falharam por esses motivos foram apagados e repetidos com o script corrigido; bugs mortos por OOM (rc 137) também.

# Lote jaguar_w08 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T10:37:18+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37961 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37961 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T11:01:39+00:00
```

Tempo de relógio: 0.41 h; 8 bugs; 19.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 8 | 8 | 0 | 8 | 0 | 1 | 7.5 | 1.00 |
| **total** | **8** | **8** | **0** | **8** | **0** | **1** | **7.5** | **1.00** |

## Status por ferramenta

- status: ok 8
- jaguar2: sem_saida 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-1761_380ef878` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.057 s <<< FAILURE! - in org.apache.flink.runtime.io.network.netty.PartitionRequestClientHandlerTest
- `bugs-dot-jar_FLINK-1922_ccd574a4` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.flink.runtime.taskmanager.TaskInputSplitProviderTest
- `bugs-dot-jar_FLINK-1985_495a5c3c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.flink.streaming.api.graph.StreamingJobGraphGeneratorTest
- `bugs-dot-jar_FLINK-2074_6bc6dbec` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.033 s <<< FAILURE! - in org.apache.flink.streaming.api.windowing.windowbuffer.SlidingTimePreReducerTest
- `bugs-dot-jar_FLINK-2082_0cfa43d7` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.135 s <<< FAILURE! - in org.apache.flink.streaming.api.ChainedRuntimeContextTest
- `bugs-dot-jar_FLINK-2412_a56aad74` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.027 s <<< FAILURE! - in org.apache.flink.runtime.io.network.partition.SpillableSubpartitionTest
- `bugs-dot-jar_FLINK-2442_30761572` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.298 s <<< FAILURE! - in org.apache.flink.api.java.operators.KeysTest
- `bugs-dot-jar_FLINK-2484_d738430c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 10, Errors: 0, Skipped: 0, Time elapsed: 0.024 s <<< FAILURE! - in org.apache.flink.streaming.runtime.io.BarrierBufferTest

## Observações do agente (rodada 4, jaguar_w08)

- **Maven:** 8/8 `ok` (BUILD SUCCESS). Em todos, a tentativa 4 (Surefire 2.22.2 forçado) foi a que gerou o resultado final, porque o Surefire 2.17 do projeto não produziu saída do Jaguar 2.
- **Jaguar 1:** 8/8 `ok`, com `control-flow-1.xml.gz` em cada bug.
- **Jaguar 2:** 0/8 com saída. Em todos, `jaguar2.csv` e `jaguar2.xml` saíram com 0 bytes, mas `jacoco.exec` tem conteúdo (cerca de 12 KB). O agente JaCoCo rodou; o listener do JUnit não gravou o CSV.
- **Hipótese não confirmada:** a injeção põe `-Djaguar2.noDump=true` no argLine (`ferramentas/nuvem/injetar_jaguar2.py`, linhas 13 e 140). Se o listener respeita essa flag e não exporta o CSV, a causa está ali. Não foi testado.
- **Ajustes locais tentados:** nenhum além do fallback automático do script (Surefire 2.22.2). Não alterei o injetor porque a regra da rodada proíbe. Os dois ajustes permitidos ficam para a próxima rodada, depois que o lote for revisado.
- **Ambiente:** a cópia inicial das ferramentas para `/tmp/jaguar_tools` deu "File exists" por corrida entre os 3 workers. Não afetou a execução.

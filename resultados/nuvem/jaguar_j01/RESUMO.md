# Lote jaguar_j01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:08+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37891 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37891 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:18:50+00:00
```

Tempo de relógio: 4.13 h; 53 bugs; 12.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 6 | 5 | 4 | 3 | 2 | 1 | 21.3 | 2.13 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 53.3 | 5.33 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 3 | 8.3 | 0.97 |
| flink | 6 | 6 | 3 | 6 | 3 | 2 | 5.4 | 0.54 |
| jackrabbit-oak | 8 | 8 | 8 | 8 | 8 | 4 | 6.8 | 0.91 |
| logging-log4j2 | 4 | 4 | 0 | 4 | 0 | 2 | 3.5 | 0.24 |
| maven | 3 | 3 | 3 | 3 | 3 | 2 | 0.3 | 0.01 |
| wicket | 13 | 13 | 13 | 13 | 13 | 8 | 4.5 | 0.99 |
| **total** | **53** | **52** | **44** | **50** | **42** | **24** | **12.6** | **11.11** |

## Status por ferramenta

- status: ok 52, falha_build 1
- jaguar2: ok 44, sem_saida 8, falha_build 1
- jaguar1: ok 50, timeout 2, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2487_f2920c26` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-4138_50db442b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.007 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.commands.CompactCommandTest
- `bugs-dot-jar_ACCUMULO-821_a450ac2f` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-907_4aeaeb2a` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2484_d738430c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 10, Errors: 0, Skipped: 0, Time elapsed: 0.034 s <<< FAILURE! - in org.apache.flink.streaming.runtime.io.BarrierBufferTest
- `bugs-dot-jar_FLINK-3260_6968a57a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.355 s <<< FAILURE! - in org.apache.flink.runtime.executiongraph.ExecutionGraphRestartTest
- `bugs-dot-jar_FLINK-3513_d90672fd` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.048 s <<< FAILURE! - in org.apache.flink.streaming.graph.StreamingJobGraphGeneratorNodeHashTest
- `bugs-dot-jar_LOG4J2-1062_4cf831b6` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.01 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-1067_4786a739` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.02 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-234_2d7d6311` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JSONRoutingAppenderTest
- `bugs-dot-jar_LOG4J2-392_731c84b5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JsonRoutingAppender2Test

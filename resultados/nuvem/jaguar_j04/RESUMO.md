# Lote jaguar_j04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:12:03+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36549 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36549 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T00:48:47+00:00
```

Tempo de relógio: 3.61 h; 53 bugs; 14.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 1 | 1 | 1 | 1 | 1 | 1.1 | 0.07 |
| camel | 6 | 6 | 6 | 6 | 6 | 3 | 54.4 | 5.44 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 3 | 11.2 | 1.31 |
| flink | 6 | 6 | 3 | 6 | 3 | 2 | 4.7 | 0.47 |
| jackrabbit-oak | 12 | 12 | 11 | 12 | 11 | 4 | 13.4 | 2.69 |
| logging-log4j2 | 4 | 4 | 2 | 4 | 2 | 1 | 1.3 | 0.08 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.7 | 0.02 |
| wicket | 12 | 8 | 8 | 8 | 8 | 2 | 3.5 | 0.70 |
| **total** | **53** | **46** | **40** | **46** | **40** | **17** | **12.2** | **10.77** |

## Status por ferramenta

- status: ok 46, falha_build 7
- jaguar2: ok 40, falha_build 7, sem_saida 6
- jaguar1: ok 46, sem_classes 7

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2748_ff8c2383` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3385_a3267d3e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3746_47c64d9a` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_FLINK-2442_30761572` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.226 s <<< FAILURE! - in org.apache.flink.api.java.operators.KeysTest
- `bugs-dot-jar_FLINK-2515_06e2da35` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 8, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.341 s <<< FAILURE! - in org.apache.flink.runtime.checkpoint.CheckpointCoordinatorTest
- `bugs-dot-jar_FLINK-2734_8b40bb7a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.008 s <<< FAILURE! - in org.apache.flink.streaming.util.keys.ArrayKeySelectorTest
- `bugs-dot-jar_OAK-3817_2a02a138` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.047 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.NodeStateAnalyzerFactoryTest
- `bugs-dot-jar_LOG4J2-104_3b12e13d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.051 s <<< FAILURE! - in org.apache.logging.log4j.EventLoggerTest
- `bugs-dot-jar_LOG4J2-113_fc3e9d2d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.035 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JSONRoutingAppenderTest
- `bugs-dot-jar_WICKET-1619_b154d12f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-16_3431e60d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2172_ea4a3f8a` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2202_24ac1a35` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

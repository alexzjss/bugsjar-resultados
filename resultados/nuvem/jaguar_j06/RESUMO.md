# Lote jaguar_j06 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T01:47:40+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43797 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43797 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:48:14+00:00
```

Tempo de relógio: 1.01 h; 53 bugs; 52.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 6 | 2 | 2 | 0 | 0 | 1 | 20.4 | 2.04 |
| camel | 6 | 6 | 6 | 6 | 6 | 1 | 54.6 | 5.46 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 3 | 8.8 | 0.88 |
| flink | 5 | 5 | 1 | 5 | 1 | 1 | 10.4 | 0.86 |
| jackrabbit-oak | 9 | 9 | 6 | 9 | 6 | 3 | 8.2 | 1.23 |
| logging-log4j2 | 6 | 5 | 1 | 5 | 1 | 0 | 14.3 | 1.43 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 0.3 | 0.01 |
| wicket | 13 | 12 | 12 | 12 | 12 | 8 | 3.6 | 0.79 |
| **total** | **53** | **47** | **36** | **45** | **34** | **19** | **14.4** | **12.71** |

## Status por ferramenta

- status: ok 47, falha_build 5, timeout 1
- jaguar2: ok 36, sem_saida 11, falha_build 5, timeout 1
- jaguar1: ok 45, sem_classes 5, timeout 2, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1348_ef0f6ddc` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-151_b007b22e` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.CombinerTest
- `bugs-dot-jar_ACCUMULO-193_c831e44d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3242_15e83709` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_FLINK-2082_0cfa43d7` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.151 s <<< FAILURE! - in org.apache.flink.streaming.api.ChainedRuntimeContextTest
- `bugs-dot-jar_FLINK-2817_5dfc897b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.flink.streaming.api.functions.source.FileMonitoringFunctionTest
- `bugs-dot-jar_FLINK-3011_a402002d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.01 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_FLINK-3534_734ba01d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.124 s <<< FAILURE! - in org.apache.flink.runtime.executiongraph.ExecutionVertexCancelTest
- `bugs-dot-jar_OAK-1270_70564c7c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.274 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexTest
- `bugs-dot-jar_OAK-3367_06812d25` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 38, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.092 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.IndexDefinitionTest
- `bugs-dot-jar_OAK-3630_fcd64766` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 19, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.03 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.AggregateTest
- `bugs-dot-jar_LOG4J2-1068_e7bbeceb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.048 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-1153_8acedb4e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.035 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-1153_9f924f10` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.042 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-464_484c865f` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-619_3b4b370e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 2.099 s <<< FAILURE! - in org.apache.logging.log4j.core.FileConfigTest
- `bugs-dot-jar_WICKET-2033_420ac965` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

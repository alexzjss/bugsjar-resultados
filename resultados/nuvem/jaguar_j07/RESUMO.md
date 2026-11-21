# Lote jaguar_j07 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:58+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33529 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33529 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:46:33+00:00
```

Tempo de relógio: 5.58 h; 53 bugs; 9.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 1 | 1 | 0 | 0 | 1 | 12.4 | 1.03 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 55.2 | 5.52 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 3 | 11.2 | 1.31 |
| flink | 2 | 2 | 0 | 2 | 0 | 0 | 6.6 | 0.22 |
| jackrabbit-oak | 8 | 8 | 5 | 8 | 5 | 3 | 8.0 | 1.07 |
| logging-log4j2 | 5 | 2 | 1 | 2 | 1 | 0 | 59.0 | 4.92 |
| maven | 4 | 4 | 4 | 4 | 4 | 2 | 0.8 | 0.06 |
| wicket | 16 | 15 | 15 | 15 | 15 | 9 | 2.9 | 0.78 |
| **total** | **53** | **45** | **39** | **44** | **38** | **20** | **16.9** | **14.90** |

## Status por ferramenta

- status: ok 45, falha_build 5, timeout 3
- jaguar2: ok 39, sem_saida 6, falha_build 5, timeout 3
- jaguar1: ok 44, sem_classes 4, sem_saida_rc1 3, sem_classes,sem_classes 1, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1358_4d10c92f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-1544_0cf2ff72` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3015_f848178e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-776_dc9f23d9` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-1496_0a4c7694` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.509 s <<< FAILURE! - in org.apache.flink.runtime.io.network.api.reader.BufferReaderTest
- `bugs-dot-jar_FLINK-1985_495a5c3c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.018 s <<< FAILURE! - in org.apache.flink.streaming.api.graph.StreamingJobGraphGeneratorTest
- `bugs-dot-jar_OAK-1668_63070cf9` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.087 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexExclusionQueryTest
- `bugs-dot-jar_OAK-2330_408a566e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 30, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 1.826 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_OAK-3879_4faf31e3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 68, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 6.103 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_LOG4J2-259_09175c8b` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.025 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JSONRoutingAppenderTest
- `bugs-dot-jar_LOG4J2-492_a759d8ae` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-639_a5a1f1a2` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.062 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderRolloverTest
- `bugs-dot-jar_LOG4J2-914_f8a42197` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.014 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_WICKET-1897_8ee095bf` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

# Lote jaguar_j20 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:44+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34889 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34889 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:12:03+00:00
```

Tempo de relógio: 4.01 h; 54 bugs; 13.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 3 | 2 | 3 | 2 | 2 | 0.9 | 0.10 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 54.4 | 5.44 |
| commons-math | 11 | 11 | 11 | 11 | 11 | 6 | 9.2 | 1.68 |
| flink | 5 | 5 | 1 | 5 | 1 | 2 | 4.3 | 0.35 |
| jackrabbit-oak | 5 | 5 | 3 | 5 | 3 | 1 | 10.3 | 0.85 |
| logging-log4j2 | 5 | 3 | 0 | 3 | 0 | 1 | 34.1 | 2.84 |
| maven | 3 | 3 | 3 | 3 | 3 | 1 | 0.6 | 0.03 |
| wicket | 12 | 10 | 10 | 10 | 10 | 6 | 3.4 | 0.68 |
| **total** | **54** | **46** | **36** | **46** | **36** | **21** | **13.3** | **11.98** |

## Status por ferramenta

- status: ok 46, falha_build 6, timeout 2
- jaguar2: ok 36, sem_saida 10, falha_build 6, timeout 2
- jaguar1: ok 46, sem_classes 6, sem_saida_rc1 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1348_6ff92b12` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-1518_df4b1985` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2962_023be574` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3218_1b35d263` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3897_699b8bf0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.427 s <<< FAILURE! - in org.apache.accumulo.master.tableOps.ShutdownTServerTest
- `bugs-dot-jar_FLINK-1761_380ef878` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.016 s <<< FAILURE! - in org.apache.flink.runtime.io.network.netty.PartitionRequestClientHandlerTest
- `bugs-dot-jar_FLINK-1978_0078c44e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.017 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.runtime.PojoSerializerTest
- `bugs-dot-jar_FLINK-2294_fef9f115` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.289 s <<< FAILURE! - in org.apache.flink.streaming.api.state.StatefulOperatorTest
- `bugs-dot-jar_FLINK-3684_e3759a5e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.724 s <<< FAILURE! - in org.apache.flink.cep.operator.CEPOperatorTest
- `bugs-dot-jar_OAK-2559_dfa87520` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 32, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.067 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.IndexDefinitionTest
- `bugs-dot-jar_OAK-2999_3bf07779` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 21, Failures: 1, Errors: 0, Skipped: 3, Time elapsed: 7.077 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexQueryTest
- `bugs-dot-jar_LOG4J2-1008_0c20bfd8` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.033 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-1372_1d12bf0e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.087 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-143_1461f1f6` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jms/MessageListener
- `bugs-dot-jar_LOG4J2-478_11763dee` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.08 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderLocationTest
- `bugs-dot-jar_LOG4J2-832_411dad65` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JsonRoutingAppender2Test
- `bugs-dot-jar_WICKET-1677_01a3dd66` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2079_ceac38b1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

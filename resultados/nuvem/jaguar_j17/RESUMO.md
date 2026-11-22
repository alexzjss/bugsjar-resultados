# Lote jaguar_j17 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:43+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41111 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41111 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:49:28+00:00
```

Tempo de relógio: 4.63 h; 54 bugs; 11.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 0 | 0 | 0 | 0 | 0 | 0.4 | 0.02 |
| camel | 7 | 7 | 7 | 7 | 7 | 3 | 54.2 | 6.33 |
| commons-math | 9 | 9 | 9 | 9 | 9 | 6 | 7.5 | 1.13 |
| flink | 3 | 3 | 0 | 3 | 0 | 1 | 7.0 | 0.35 |
| jackrabbit-oak | 9 | 8 | 7 | 8 | 7 | 2 | 10.8 | 1.63 |
| logging-log4j2 | 6 | 4 | 1 | 4 | 1 | 1 | 31.9 | 3.19 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 0.3 | 0.01 |
| wicket | 15 | 15 | 15 | 15 | 15 | 10 | 4.5 | 1.12 |
| **total** | **54** | **48** | **41** | **48** | **41** | **25** | **15.3** | **13.77** |

## Status por ferramenta

- status: ok 48, falha_build 3, timeout 3
- jaguar2: ok 41, sem_saida 7, falha_build 3, timeout 3
- jaguar1: ok 48, sem_saida_rc1 3, sem_classes 2, sem_classes,sem_classes,sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1986_2d97b875` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes,sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-4029_5ca779a0` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_FLINK-2763_af477563` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.008 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_FLINK-2802_88a97768` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.297 s <<< FAILURE! - in org.apache.flink.streaming.api.streamtask.StreamIterationHeadTest
- `bugs-dot-jar_FLINK-3052_8dc70f2e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 9, Failures: 2, Errors: 1, Skipped: 0, Time elapsed: 0.303 s <<< FAILURE! - in org.apache.flink.optimizer.IterationsCompilerTest
- `bugs-dot-jar_OAK-2250_08b25cb0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 27, Failures: 1, Errors: 0, Skipped: 2, Time elapsed: 3.263 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_OAK-3333_194999ed` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_LOG4J2-1046_11960820` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.016 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-177_f91ce934` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.01 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JSONRoutingAppenderTest
- `bugs-dot-jar_LOG4J2-359_1df1db27` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.117 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderLocationTest
- `bugs-dot-jar_LOG4J2-470_50340d0c` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-834_d3989b40` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.021 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest

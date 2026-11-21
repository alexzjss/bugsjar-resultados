# Lote jaguar_j08 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:49+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45469 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45469 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:38:24+00:00
```

Tempo de relógio: 4.44 h; 53 bugs; 11.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 1 | 1 | 1 | 1 | 0 | 0.6 | 0.08 |
| camel | 6 | 6 | 6 | 6 | 6 | 1 | 52.2 | 5.22 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 4 | 8.5 | 0.85 |
| flink | 4 | 4 | 1 | 4 | 1 | 1 | 2.7 | 0.18 |
| jackrabbit-oak | 8 | 7 | 6 | 7 | 6 | 2 | 14.1 | 1.88 |
| logging-log4j2 | 7 | 4 | 1 | 4 | 1 | 1 | 36.7 | 4.28 |
| maven | 2 | 2 | 2 | 2 | 2 | 0 | 1.1 | 0.04 |
| wicket | 12 | 11 | 11 | 11 | 11 | 4 | 3.8 | 0.75 |
| **total** | **53** | **41** | **34** | **41** | **34** | **13** | **15.0** | **13.28** |

## Status por ferramenta

- status: ok 41, falha_build 8, timeout 4
- jaguar2: ok 34, falha_build 8, sem_saida 7, timeout 4
- jaguar1: ok 41, sem_classes 7, sem_saida_rc1 4, sem_classes,sem_classes,sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1312_d9ab8449` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-1505_994df698` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-1732_941e3cb1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2659_019edb16` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes,sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3150_72fd6bec` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3408_81d25bc2` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_FLINK-2437_a41bc8cc` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 58, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.065 s <<< FAILURE! - in org.apache.flink.api.java.type.extractor.TypeExtractorTest
- `bugs-dot-jar_FLINK-2713_63d9800e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.271 s <<< FAILURE! - in org.apache.flink.streaming.api.state.StatefulOperatorTest
- `bugs-dot-jar_FLINK-2812_e494c279` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 4, Skipped: 0, Time elapsed: 0.028 s <<< FAILURE! - in org.apache.flink.streaming.api.AggregationFunctionTest
- `bugs-dot-jar_OAK-1081_4ce4e3c9` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 33.263 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.security.privilege.PrivilegeRegistrationTest
- `bugs-dot-jar_OAK-3123_f3c9c818` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_LOG4J2-147_17296089` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jms/MessageListener
- `bugs-dot-jar_LOG4J2-310_3f1e0fdc` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.13 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderLocationTest
- `bugs-dot-jar_LOG4J2-395_a19ecc9e` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.086 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderLocationTest
- `bugs-dot-jar_LOG4J2-56_3eb44094` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.014 s <<< FAILURE! - in org.apache.logging.log4j.LevelTest
- `bugs-dot-jar_LOG4J2-94_d8af1c93` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.024 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.RoutingAppenderTest
- `bugs-dot-jar_LOG4J2-991_3cee912e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.019 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_WICKET-1886_5226978a` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

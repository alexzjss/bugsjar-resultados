# Lote jaguar_j09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:41+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42849 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42849 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:09:45+00:00
```

Tempo de relógio: 4.97 h; 53 bugs; 10.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 2 | 0 | 0 | 1 | 60.5 | 2.02 |
| camel | 6 | 6 | 6 | 6 | 6 | 0 | 53.1 | 5.31 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 5 | 7.8 | 0.91 |
| flink | 2 | 2 | 1 | 2 | 1 | 1 | 11.6 | 0.39 |
| jackrabbit-oak | 12 | 12 | 10 | 12 | 10 | 6 | 11.1 | 2.23 |
| logging-log4j2 | 6 | 5 | 1 | 5 | 1 | 0 | 13.0 | 1.30 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.4 | 0.01 |
| wicket | 16 | 13 | 13 | 13 | 13 | 6 | 3.5 | 0.93 |
| **total** | **53** | **49** | **42** | **47** | **40** | **20** | **14.8** | **13.09** |

## Status por ferramenta

- status: ok 49, falha_build 3, timeout 1
- jaguar2: ok 42, sem_saida 8, falha_build 2, timeout 1
- jaguar1: ok 47, timeout 2, sem_saida_rc1 2, sem_classes 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-217_46f62443` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-218_15476a0d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-3251_117ba95f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_OAK-1516_7c62bd81` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 14, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 2.563 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexQueryTest
- `bugs-dot-jar_OAK-3920_99996c25` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 3.145 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.OakDirectoryTest
- `bugs-dot-jar_LOG4J2-1058_c8fd3c53` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.008 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-1310_c6318b63` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.022 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-398_2c966ad9` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-410_8f0c4871` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0 s <<< FAILURE! - in org.apache.logging.slf4j.SerializeTest
- `bugs-dot-jar_LOG4J2-581_bb02fa15` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.012 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JsonRoutingAppender2Test
- `bugs-dot-jar_WICKET-1931_986848f7` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2261_089303f4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5662_9aec4f33` maven=falha_build jaguar2=sem_saida jaguar1=sem_saida_rc1: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.22.2:test (default-test) on project wicket-spring: Execution default-test of goal org.apache.maven.p

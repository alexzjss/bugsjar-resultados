# Lote jaguar_j15 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:51+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38013 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38013 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:36:23+00:00
```

Tempo de relógio: 5.41 h; 54 bugs; 10.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 3 | 3 | 0 | 0 | 2 | 45.5 | 3.03 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 57.6 | 5.76 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 3 | 8.4 | 0.70 |
| flink | 3 | 3 | 1 | 3 | 1 | 1 | 7.7 | 0.38 |
| jackrabbit-oak | 15 | 15 | 12 | 15 | 12 | 5 | 12.9 | 3.24 |
| logging-log4j2 | 3 | 2 | 0 | 2 | 0 | 0 | 21.4 | 1.07 |
| maven | 4 | 4 | 4 | 4 | 4 | 1 | 0.6 | 0.04 |
| wicket | 14 | 13 | 13 | 13 | 13 | 5 | 4.0 | 0.94 |
| **total** | **54** | **51** | **44** | **48** | **41** | **19** | **16.8** | **15.16** |

## Status por ferramenta

- status: ok 51, falha_build 2, timeout 1
- jaguar2: ok 44, sem_saida 7, falha_build 2, timeout 1
- jaguar1: ok 48, timeout 3, sem_classes 2, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-189_cd7feb4d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.046 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.user.RegExFilterTest
- `bugs-dot-jar_ACCUMULO-334_9d8cc45d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-3475_7651b777` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-414_116d5928` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2707_3e233a38` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.569 s <<< FAILURE! - in org.apache.flink.streaming.api.state.StatefulOperatorTest
- `bugs-dot-jar_FLINK-2754_68912126` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.007 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_OAK-1614_86edbffb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 16, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 1.802 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexQueryTest
- `bugs-dot-jar_OAK-2434_8159fc21` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 35, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 2.693 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_OAK-3110_d10362c0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 21, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.307 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.IndexCopierTest
- `bugs-dot-jar_LOG4J2-492_24a3bed4` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-742_4b77622b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.011 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JsonRoutingAppender2Test
- `bugs-dot-jar_LOG4J2-763_97203de8` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.logging.log4j.message.MessageFormatMessageTest
- `bugs-dot-jar_WICKET-2350_cd281092` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

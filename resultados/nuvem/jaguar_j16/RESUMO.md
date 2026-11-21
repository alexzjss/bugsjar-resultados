# Lote jaguar_j16 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:47+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41289 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41289 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:32:26+00:00
```

Tempo de relógio: 4.34 h; 54 bugs; 12.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 2 | 1 | 1 | 0 | 1 | 21.7 | 1.09 |
| camel | 6 | 6 | 6 | 6 | 6 | 1 | 53.8 | 5.38 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 3 | 8.2 | 0.82 |
| flink | 4 | 4 | 2 | 4 | 2 | 0 | 9.4 | 0.63 |
| jackrabbit-oak | 15 | 14 | 13 | 14 | 13 | 6 | 14.9 | 3.72 |
| logging-log4j2 | 4 | 4 | 1 | 4 | 1 | 0 | 2.4 | 0.16 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.2 | 0.00 |
| wicket | 15 | 14 | 14 | 14 | 14 | 9 | 4.5 | 1.13 |
| **total** | **54** | **51** | **44** | **50** | **43** | **20** | **14.4** | **12.93** |

## Status por ferramenta

- status: ok 51, falha_build 2, timeout 1
- jaguar2: ok 44, sem_saida 7, falha_build 2, timeout 1
- jaguar1: ok 50, sem_classes 2, timeout 1, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-193_8ad5a888` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! -- in org.apache.accumulo.core.data.KeyTest
- `bugs-dot-jar_ACCUMULO-3718_73ce9cfb` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-4098_a2c2d38a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.021 s <<< FAILURE! - in org.apache.accumulo.core.util.UnsynchronizedBufferTest
- `bugs-dot-jar_FLINK-2412_a56aad74` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.027 s <<< FAILURE! - in org.apache.flink.runtime.io.network.partition.SpillableSubpartitionTest
- `bugs-dot-jar_FLINK-3107_937963e3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] [11/20/2026 23:18:40.431] [TestingActorSystem-akka.actor.default-dispatcher-2] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-3137_c65b07c3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 23, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.127 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.IndexPlannerTest
- `bugs-dot-jar_OAK-3324_5f863af6` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_LOG4J2-219_ed951c76` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.016 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JSONRoutingAppenderTest
- `bugs-dot-jar_LOG4J2-668_60f64cc1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.031 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.JsonRoutingAppender2Test
- `bugs-dot-jar_LOG4J2-811_7bb1ad47` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.019 s <<< FAILURE! - in org.apache.logging.log4j.simple.SimpleLoggerTest
- `bugs-dot-jar_WICKET-2368_fae1601b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

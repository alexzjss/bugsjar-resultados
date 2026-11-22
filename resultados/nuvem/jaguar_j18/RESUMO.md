# Lote jaguar_j18 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:49+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45443 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45443 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:16:39+00:00
```

Tempo de relógio: 5.08 h; 54 bugs; 10.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 1 | 1 | 1 | 1 | 1 | 0.6 | 0.03 |
| camel | 7 | 7 | 7 | 7 | 7 | 2 | 53.0 | 6.18 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 1 | 10.0 | 0.83 |
| flink | 5 | 5 | 2 | 5 | 2 | 0 | 6.1 | 0.51 |
| jackrabbit-oak | 14 | 13 | 8 | 13 | 8 | 7 | 10.7 | 2.49 |
| logging-log4j2 | 4 | 1 | 0 | 1 | 0 | 0 | 61.8 | 4.12 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.4 | 0.01 |
| wicket | 14 | 14 | 14 | 14 | 14 | 7 | 4.4 | 1.02 |
| **total** | **54** | **48** | **39** | **48** | **39** | **19** | **16.9** | **15.21** |

## Status por ferramenta

- status: ok 48, timeout 4, falha_build 2
- jaguar2: ok 39, sem_saida 9, timeout 4, falha_build 2
- jaguar1: ok 48, sem_saida_rc1 4, sem_classes 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1199_813109d7` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2520_a64151e6` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.flink.runtime.instance.InstanceConnectionInfoTest
- `bugs-dot-jar_FLINK-2109_d594d024` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 19, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.212 s <<< FAILURE! - in org.apache.flink.runtime.taskmanager.TaskTest
- `bugs-dot-jar_FLINK-3267_ed3810b1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.177 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.runtime.kryo.KryoGenericTypeSerializerTest
- `bugs-dot-jar_OAK-1093_d7f0f180` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 30, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 4.623 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_OAK-2439_beaca1a4` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.109 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.IndexPlannerTest
- `bugs-dot-jar_OAK-3442_17032c50` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 19, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 1.434 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexTest
- `bugs-dot-jar_OAK-3510_01f5a26f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.092 s <<< FAILURE! - in org.apache.jackrabbit.oak.spi.security.authentication.external.ExternalIdentityRef
- `bugs-dot-jar_OAK-3769_306a9e00` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 67, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 5.716 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_OAK-3903_690fb9f4` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_LOG4J2-359_296ea4a5` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-430_238ce8aa` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.112 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppenderLocationTest
- `bugs-dot-jar_LOG4J2-466_7b9e48e8` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.017 s <<< FAILURE! - in org.apache.logging.log4j.core.helpers.FileUtilsTest
- `bugs-dot-jar_LOG4J2-813_0bea17d7` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.005 s <<< FAILURE! - in org.apache.logging.log4j.MarkerTest

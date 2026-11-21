# Lote jaguar_j14 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:50+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38317 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38317 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:45:19+00:00
```

Tempo de relógio: 4.56 h; 54 bugs; 11.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 2 | 1 | 1 | 0 | 1 | 13.3 | 1.10 |
| camel | 6 | 6 | 6 | 6 | 6 | 3 | 53.1 | 5.31 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 3 | 10.7 | 1.25 |
| flink | 4 | 4 | 1 | 4 | 1 | 1 | 3.0 | 0.20 |
| jackrabbit-oak | 14 | 14 | 10 | 14 | 10 | 7 | 8.5 | 1.99 |
| logging-log4j2 | 2 | 1 | 1 | 1 | 1 | 1 | 30.2 | 1.01 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 1.0 | 0.02 |
| wicket | 15 | 15 | 15 | 15 | 15 | 10 | 4.1 | 1.03 |
| **total** | **54** | **50** | **42** | **49** | **41** | **26** | **13.2** | **11.90** |

## Status por ferramenta

- status: ok 50, falha_build 3, timeout 1
- jaguar2: ok 42, sem_saida 8, falha_build 3, timeout 1
- jaguar1: ok 49, sem_classes 3, timeout 1, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1800_8ec4cb84` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3474_cfb832a1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3634_9339ecf8` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-4138_4d23d784` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.005 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.commands.CompactCommandTest
- `bugs-dot-jar_ACCUMULO-633_8dad5e0f` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-1951_adb321d6` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.025 s <<< FAILURE! - in org.apache.flink.optimizer.plantranslate.TempInIterationsTest
- `bugs-dot-jar_FLINK-2074_6bc6dbec` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.001 s <<< FAILURE! - in org.apache.flink.streaming.api.windowing.windowbuffer.SlidingTimePreReducerTest
- `bugs-dot-jar_FLINK-2874_17e7b423` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.024 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.PojoTypeInfoTest
- `bugs-dot-jar_OAK-1096_be44b816` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 33, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 4.037 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_OAK-2029_e30023ba` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.324 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexTest
- `bugs-dot-jar_OAK-3020_147515ae` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 17, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 1.23 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexTest
- `bugs-dot-jar_OAK-3318_e12e2052` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 61, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 7.162 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_LOG4J2-492_61ccbb95` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer

# Lote jaguar_j19 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T01:11:11+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37373 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37373 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:11:12+00:00
```

Tempo de relógio: 0.00 h; 51 bugs; 183600.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 2 | 2 | 2 | 2 | 1 | 0.8 | 0.06 |
| camel | 7 | 7 | 7 | 7 | 7 | 4 | 53.4 | 6.23 |
| commons-math | 9 | 9 | 9 | 9 | 9 | 6 | 8.0 | 1.20 |
| flink | 3 | 3 | 1 | 3 | 1 | 0 | 9.4 | 0.47 |
| jackrabbit-oak | 13 | 13 | 10 | 13 | 10 | 4 | 12.7 | 2.75 |
| logging-log4j2 | 2 | 2 | 1 | 2 | 1 | 0 | 0.5 | 0.02 |
| wicket | 12 | 10 | 10 | 10 | 10 | 4 | 3.3 | 0.67 |
| **total** | **51** | **46** | **40** | **46** | **40** | **19** | **13.4** | **11.40** |

## Status por ferramenta

- status: ok 46, falha_build 5
- jaguar2: ok 40, sem_saida 6, falha_build 5
- jaguar1: ok 46, sem_classes 5

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1518_dc95cb69` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-2928_f99b5654` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3383_97f16db4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>com.google.guava</groupId>
- `bugs-dot-jar_FLINK-2447_5546a1ef` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 22, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.054 s <<< FAILURE! - in org.apache.flink.api.java.type.extractor.PojoTypeExtractionTest
- `bugs-dot-jar_FLINK-3256_44061882` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.02 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_OAK-2388_487de751` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.OakDirectoryTest
- `bugs-dot-jar_OAK-2426_920f32d0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 17, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.045 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.AggregateTest
- `bugs-dot-jar_OAK-3156_786b3d76` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.437 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexSuggestionTest
- `bugs-dot-jar_LOG4J2-793_73400bfb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 12, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.471 s <<< FAILURE! - in org.apache.logging.slf4j.LoggerTest
- `bugs-dot-jar_WICKET-2057_e2d88568` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2337_36a41358` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

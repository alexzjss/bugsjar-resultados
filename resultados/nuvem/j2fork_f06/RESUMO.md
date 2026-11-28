# Lote j2fork_f06 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T01:05:15+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39165 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39165 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T06:05:25+00:00
```

Tempo de relógio: 5.00 h; 57 bugs; 11.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 6 | 5 | 3 | 4 | 3 | 1 | 51.3 | 5.13 |
| camel | 7 | 6 | 5 | 6 | 6 | 1 | 43.9 | 5.12 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 3 | 5.2 | 0.26 |
| flink | 4 | 4 | 2 | 4 | 2 | 2 | 1.8 | 0.12 |
| jackrabbit-oak | 14 | 11 | 10 | 11 | 10 | 4 | 16.2 | 3.78 |
| logging-log4j2 | 5 | 4 | 2 | 4 | 4 | 0 | 62.7 | 5.23 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.00 |
| wicket | 17 | 13 | 13 | 13 | 13 | 4 | 3.6 | 1.01 |
| **total** | **57** | **47** | **39** | **46** | **42** | **15** | **21.7** | **20.65** |

## Status por ferramenta

- status: ok 47, falha_build 8, timeout 2
- jaguar2: ok 39, sem_saida 8, falha_build 8, timeout 2
- matriz: ok 46, falha_build 8, sem_matriz 3

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.115 s <<< FAILURE! - in org.apache.accumulo.server.ServerOptsTest
- `bugs-dot-jar_ACCUMULO-3055_94c2a31f` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 2.839 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterStartStopTest
- `bugs-dot-jar_ACCUMULO-366_db4a291f` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_CAMEL-3281_f7dd2fff` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_CAMEL-9673_7944093f` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 3, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 1.993 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-2658_ce68cbd9` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 10, Failures: 0, Errors: 5, Skipped: 0, Time elapsed: 0.201 s <<< FAILURE! - in org.apache.flink.stormcompatibility.api.FlinkTopologyTest
- `bugs-dot-jar_FLINK-2812_e494c279` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.913 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_OAK-1225_3535afe2` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 57.427 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-1793_16225d51` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-537_a8493efc` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_OAK-766_6fc5ea9d` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-1061_86d8944f` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.038 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-1372_1d12bf0e` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.511 s <<< FAILURE! - in org.apache.logging.log4j.MarkerMixInXmlTest
- `bugs-dot-jar_LOG4J2-464_484c865f` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-16_3431e60d` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-16_6c5083b4` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-1931_986848f7` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2261_089303f4` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

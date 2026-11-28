# Lote j2fork_f19 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T08:41:49+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33207 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33207 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T16:43:25+00:00
```

Tempo de relógio: 8.03 h; 59 bugs; 7.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 4 | 3 | 4 | 3 | 1 | 63.4 | 5.28 |
| camel | 9 | 7 | 7 | 7 | 7 | 3 | 28.9 | 4.33 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 2 | 12.6 | 1.05 |
| flink | 4 | 4 | 1 | 4 | 1 | 0 | 4.3 | 0.28 |
| jackrabbit-oak | 16 | 12 | 10 | 12 | 10 | 6 | 18.9 | 5.05 |
| logging-log4j2 | 2 | 1 | 1 | 2 | 2 | 0 | 150.4 | 5.01 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.3 | 0.01 |
| wicket | 16 | 15 | 15 | 15 | 15 | 9 | 3.3 | 0.87 |
| **total** | **59** | **50** | **44** | **51** | **45** | **22** | **22.3** | **21.89** |

## Status por ferramenta

- status: ok 50, falha_build 7, timeout 2
- jaguar2: ok 44, falha_build 7, sem_saida 6, timeout 2
- matriz: ok 51, falha_build 7, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2928_f99b5654` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.142 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-412_5594b2e0` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_CAMEL-3690_2a3f3392` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3709_4c37e773` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-1496_0a4c7694` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 1.375 s <<< FAILURE! - in org.apache.flink.runtime.types.StringRecordTest
- `bugs-dot-jar_FLINK-2082_0cfa43d7` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.092 s <<< FAILURE! - in org.apache.flink.streaming.runtime.partitioner.ForwardPartitionerTest
- `bugs-dot-jar_FLINK-2802_88a97768` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 1.06 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_OAK-1081_4ce4e3c9` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 4, Skipped: 0, Time elapsed: 12.794 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.security.user.GroupImportAbortTest
- `bugs-dot-jar_OAK-1227_117b0a3d` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 50.485 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-185_7fe28a0e` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.4-SNAPSHOT
- `bugs-dot-jar_OAK-4359_002c5845` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-614_6feacf6b` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_OAK-782_45b110e1` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-344_8dead3bb` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-1619_b154d12f` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

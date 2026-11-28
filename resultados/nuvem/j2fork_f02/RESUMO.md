# Lote j2fork_f02 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-24T19:13:02+00:00
workers=3
nproc=4
Mem:              15           0           7           0           7          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35639 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35639 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T00:13:09+00:00
```

Tempo de relógio: 5.00 h; 57 bugs; 11.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 5 | 4 | 4 | 4 | 2 | 2.5 | 0.21 |
| camel | 6 | 6 | 6 | 6 | 6 | 1 | 36.6 | 3.66 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 4 | 10.8 | 1.08 |
| flink | 4 | 4 | 2 | 4 | 2 | 1 | 1.3 | 0.08 |
| jackrabbit-oak | 15 | 11 | 11 | 11 | 11 | 4 | 7.1 | 1.78 |
| logging-log4j2 | 4 | 3 | 3 | 4 | 4 | 1 | 76.6 | 5.11 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.3 | 0.01 |
| wicket | 15 | 14 | 14 | 14 | 14 | 6 | 3.3 | 0.81 |
| **total** | **57** | **51** | **48** | **51** | **49** | **20** | **13.4** | **12.75** |

## Status por ferramenta

- status: ok 51, falha_build 5, timeout 1
- jaguar2: ok 48, falha_build 5, sem_saida 3, timeout 1
- matriz: ok 51, falha_build 5, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-1986_2d97b875` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.108 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_FLINK-2447_5546a1ef` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.255 s <<< FAILURE! - in org.apache.flink.api.java.operator.FirstNOperatorTest
- `bugs-dot-jar_FLINK-2968_59685903` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.86 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_OAK-479_3270e761` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_OAK-520_ec961a38` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_OAK-738_8ed779dc` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_OAK-93_0be7e8f0` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.3-SNAPSHOT
- `bugs-dot-jar_LOG4J2-259_09175c8b` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-2033_420ac965` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

# Lote j2fork_f05 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-24T23:58:01+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34967 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34967 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T04:58:14+00:00
```

Tempo de relógio: 5.00 h; 57 bugs; 11.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 1 | 1 | 1 | 1 | 1.3 | 0.09 |
| camel | 9 | 7 | 6 | 7 | 7 | 2 | 38.7 | 5.81 |
| commons-math | 9 | 9 | 9 | 9 | 9 | 4 | 13.7 | 2.06 |
| flink | 5 | 5 | 2 | 5 | 2 | 1 | 3.3 | 0.27 |
| jackrabbit-oak | 11 | 10 | 10 | 10 | 10 | 2 | 8.6 | 1.58 |
| logging-log4j2 | 3 | 2 | 2 | 3 | 3 | 0 | 101.7 | 5.08 |
| maven | 3 | 3 | 3 | 3 | 3 | 2 | 0.7 | 0.03 |
| wicket | 13 | 12 | 12 | 12 | 12 | 5 | 2.4 | 0.51 |
| **total** | **57** | **52** | **45** | **50** | **47** | **17** | **16.2** | **15.43** |

## Status por ferramenta

- status: ok 52, falha_build 4, timeout 1
- jaguar2: ok 45, sem_saida 7, falha_build 4, timeout 1
- matriz: ok 50, falha_build 4, sem_matriz 3

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2671_17344890` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.127 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.087 s <<< FAILURE! - in org.apache.accumulo.server.ServerOptsTest
- `bugs-dot-jar_ACCUMULO-3634_9339ecf8` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.1 s <<< FAILURE! - in org.apache.accumulo.server.ServerOptsTest
- `bugs-dot-jar_CAMEL-3757_c1b2f2f8` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3789_9319e139` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-9143_08077733` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.461 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-1761_380ef878` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.912 s <<< FAILURE! - in org.apache.flink.runtime.types.StringRecordTest
- `bugs-dot-jar_FLINK-2294_fef9f115` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.128 s <<< FAILURE! - in org.apache.flink.streaming.util.FieldAccessorTest
- `bugs-dot-jar_FLINK-2442_30761572` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.245 s <<< FAILURE! - in org.apache.flink.api.java.operator.FirstNOperatorTest
- `bugs-dot-jar_OAK-4166_374e3f3d` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_LOG4J2-398_2c966ad9` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-2172_ea4a3f8a` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

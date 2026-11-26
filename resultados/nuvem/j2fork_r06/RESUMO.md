# Lote j2fork_r06 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T15:19:36+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34311 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34311 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T17:02:04+00:00
```

Tempo de relógio: 1.71 h; 25 bugs; 14.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 2 | 2 | 2 | 1 | 3.9 | 0.19 |
| camel | 1 | 1 | 0 | 1 | 1 | 0 | 102.3 | 1.71 |
| commons-math | 1 | 1 | 1 | 1 | 1 | 0 | 21.3 | 0.35 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 9.8 | 0.16 |
| jackrabbit-oak | 9 | 6 | 6 | 6 | 6 | 0 | 8.2 | 1.24 |
| maven | 2 | 2 | 2 | 2 | 2 | 0 | 0.3 | 0.01 |
| wicket | 8 | 6 | 6 | 6 | 5 | 5 | 4.0 | 0.53 |
| **total** | **25** | **20** | **18** | **19** | **18** | **6** | **10.1** | **4.19** |

## Status por ferramenta

- status: ok 20, falha_build 5
- jaguar2: ok 18, falha_build 5, sem_saida 2
- matriz: ok 19, falha_build 5, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2748_ff8c2383` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.108 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_CAMEL-9243_1957a828` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.692 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_OAK-2047_a0a495f0` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-509_b896c926` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_OAK-740_35a7f014` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_WICKET-2060_0578d6ee` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-428_d906576c` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Some problems were encountered while processing the POMs:

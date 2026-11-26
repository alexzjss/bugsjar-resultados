# Lote j2fork_g08 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:43+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43721 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43721 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:37:11+00:00
```

Tempo de relógio: 7.01 h; 28 bugs; 4.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 2 | 2 | 2 | 1 | 1.4 | 0.07 |
| camel | 3 | 2 | 1 | 2 | 2 | 1 | 50.3 | 2.51 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 9.6 | 0.16 |
| jackrabbit-oak | 11 | 10 | 10 | 10 | 9 | 5 | 8.2 | 1.50 |
| logging-log4j2 | 3 | 0 | 0 | 3 | 3 | 0 | 120.1 | 6.01 |
| wicket | 7 | 7 | 7 | 7 | 7 | 4 | 4.3 | 0.51 |
| **total** | **28** | **23** | **21** | **25** | **24** | **11** | **23.1** | **10.76** |

## Status por ferramenta

- status: ok 23, timeout 3, falha_build 2
- jaguar2: ok 21, timeout 3, sem_saida 2, falha_build 2
- matriz: ok 25, falha_build 2, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 4.468 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest
- `bugs-dot-jar_CAMEL-3448_b345dd82` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-9124_9da2c05a` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.553 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_OAK-644_55a4f738` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-139_50e19247` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-147_17296089` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-430_238ce8aa` maven=timeout jaguar2=timeout matriz=ok: 

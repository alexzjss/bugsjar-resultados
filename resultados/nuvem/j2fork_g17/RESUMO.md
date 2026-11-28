# Lote j2fork_g17 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:28+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34019 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34019 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:37:13+00:00
```

Tempo de relógio: 1.51 h; 26 bugs; 17.2 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 3 | 3 | 3 | 1 | 1.4 | 0.09 |
| camel | 4 | 4 | 4 | 4 | 4 | 3 | 41.6 | 2.77 |
| commons-math | 2 | 2 | 2 | 2 | 2 | 1 | 17.9 | 0.60 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 1.9 | 0.03 |
| jackrabbit-oak | 4 | 1 | 1 | 1 | 1 | 1 | 1.9 | 0.13 |
| logging-log4j2 | 3 | 3 | 2 | 3 | 3 | 0 | 2.7 | 0.13 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.00 |
| wicket | 7 | 6 | 6 | 6 | 6 | 0 | 4.2 | 0.49 |
| **total** | **26** | **22** | **20** | **21** | **21** | **6** | **9.8** | **4.25** |

## Status por ferramenta

- status: ok 22, falha_build 4
- jaguar2: ok 20, falha_build 4, sem_saida 2
- matriz: ok 21, falha_build 4, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2962_023be574` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.171 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_OAK-1269_b8fe2ded` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.13-SNAPSHOT
- `bugs-dot-jar_OAK-208_daf9a4ef` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.4-SNAPSHOT
- `bugs-dot-jar_OAK-554_3f51fb09` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_LOG4J2-1062_4cf831b6` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 5, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.024 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_WICKET-172_99e22ce4` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

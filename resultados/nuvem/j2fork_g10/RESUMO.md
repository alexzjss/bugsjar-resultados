# Lote j2fork_g10 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:35+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45829 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45829 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T02:27:44+00:00
```

Tempo de relógio: 2.85 h; 27 bugs; 9.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 3 | 3 | 3 | 3 | 3 | 1 | 42.5 | 2.13 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 3 | 11.0 | 0.92 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 10.6 | 0.18 |
| jackrabbit-oak | 8 | 7 | 6 | 7 | 6 | 2 | 7.6 | 1.01 |
| logging-log4j2 | 1 | 0 | 0 | 1 | 1 | 0 | 120.1 | 2.00 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.8 | 0.03 |
| wicket | 7 | 7 | 7 | 7 | 7 | 4 | 3.7 | 0.43 |
| **total** | **27** | **25** | **24** | **26** | **25** | **11** | **14.9** | **6.69** |

## Status por ferramenta

- status: ok 25, falha_build 1, timeout 1
- jaguar2: ok 24, sem_saida 1, falha_build 1, timeout 1
- matriz: ok 26, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_OAK-1731_024e5d37` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 9.114 s <<< FAILURE! - in org.apache.jackrabbit.oak.upgrade.RepositoryUpgradeTest
- `bugs-dot-jar_OAK-238_24ce6788` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.5-SNAPSHOT
- `bugs-dot-jar_LOG4J2-395_a19ecc9e` maven=timeout jaguar2=timeout matriz=ok: 

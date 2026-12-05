# Lote j2fork_c03 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-12-04T23:16:10+00:00
workers=3
nproc=4
Mem:              15           0           3           0          12          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33103 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33103 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T01:51:44+00:00
```

Tempo de relógio: 2.59 h; 25 bugs; 9.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 6 | 6 | 6 | 6 | 6 | 2 | 9.1 | 0.91 |
| flink | 4 | 4 | 4 | 4 | 4 | 2 | 2.5 | 0.17 |
| jackrabbit-oak | 6 | 4 | 4 | 5 | 4 | 2 | 2.5 | 0.25 |
| logging-log4j2 | 5 | 4 | 4 | 5 | 5 | 1 | 27.1 | 2.26 |
| wicket | 4 | 3 | 4 | 4 | 4 | 3 | 2.5 | 0.17 |
| **total** | **25** | **21** | **22** | **24** | **23** | **10** | **9.0** | **3.75** |

## Status por ferramenta

- status: ok 21, falha_build 2, timeout 1, sem_testes 1
- jaguar2: ok 22, sem_saida 1, falha_build 1, timeout 1
- matriz: ok 24, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_OAK-2047_a0a495f0` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 9, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 4.875 s <<< FAILURE! - in org.apache.jackrabbit.oak.upgrade.RepositoryUpgradeTest
- `bugs-dot-jar_OAK-4431_7441a3d5` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_LOG4J2-147_17296089` maven=timeout jaguar2=timeout matriz=ok: 

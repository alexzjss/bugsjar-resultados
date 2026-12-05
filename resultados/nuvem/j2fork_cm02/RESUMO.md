# Lote j2fork_cm02 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-12-04T23:13:17+00:00
workers=1
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33011 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33011 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T00:59:13+00:00
```

Tempo de relógio: 1.77 h; 4 bugs; 2.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| jackrabbit-oak | 4 | 4 | 1 | 4 | 1 | 2 | 26.5 | 1.76 |
| **total** | **4** | **4** | **1** | **4** | **1** | **2** | **26.5** | **1.76** |

## Status por ferramenta

- status: ok 4
- jaguar2: sem_saida 3, ok 1
- matriz: ok 4

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_OAK-1225_3535afe2` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 37.092 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-1227_117b0a3d` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 35.84 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-3897_94c6c575` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 2, Skipped: 0, Time elapsed: 1.801 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.DocumentMKResetTest

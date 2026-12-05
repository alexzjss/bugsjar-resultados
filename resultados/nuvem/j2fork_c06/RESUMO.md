# Lote j2fork_c06 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-12-05T04:59:46+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45981 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45981 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T05:51:59+00:00
```

Tempo de relógio: 0.87 h; 25 bugs; 28.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 5 | 5 | 5 | 5 | 1 | 4.5 | 0.37 |
| flink | 5 | 5 | 5 | 5 | 5 | 1 | 10.8 | 0.90 |
| jackrabbit-oak | 8 | 7 | 7 | 7 | 7 | 5 | 2.1 | 0.28 |
| logging-log4j2 | 4 | 4 | 4 | 4 | 4 | 1 | 5.1 | 0.34 |
| wicket | 3 | 3 | 3 | 3 | 3 | 3 | 2.8 | 0.14 |
| **total** | **25** | **24** | **24** | **24** | **24** | **11** | **4.9** | **2.04** |

## Status por ferramenta

- status: ok 24, falha_build 1
- jaguar2: ok 24, falha_build 1
- matriz: ok 24, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_OAK-4351_59a83d23` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT

# Lote jaguar_k05 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T22:55:46+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44071 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44071 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-20T23:06:08+00:00
```

Tempo de relógio: 0.17 h; 8 bugs; 46.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| commons-math | 1 | 1 | 1 | 1 | 1 | 1 | 4.3 | 0.07 |
| flink | 2 | 2 | 2 | 2 | 2 | 1 | 4.4 | 0.15 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 1 | 0.6 | 0.01 |
| maven | 1 | 1 | 1 | 1 | 1 | 1 | 0.8 | 0.01 |
| wicket | 3 | 2 | 2 | 2 | 2 | 2 | 3.3 | 0.17 |
| **total** | **8** | **7** | **7** | **7** | **7** | **6** | **3.0** | **0.41** |

## Status por ferramenta

- status: ok 7, falha_build 1
- jaguar2: ok 7, falha_build 1
- jaguar1: ok 7, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_WICKET-2057_e2d88568` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

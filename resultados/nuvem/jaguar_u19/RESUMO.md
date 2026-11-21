# Lote jaguar_u19 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:53:29+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44907 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44907 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:11:12+00:00
```

Tempo de relógio: 0.30 h; 8 bugs; 27.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 0 | 0 | 0 | 0 | 0 | 0.4 | 0.01 |
| flink | 4 | 4 | 4 | 4 | 4 | 2 | 5.2 | 0.35 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 2 | 3.1 | 0.10 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 1 | 10.9 | 0.18 |
| **total** | **8** | **7** | **7** | **7** | **7** | **5** | **4.8** | **0.64** |

## Status por ferramenta

- status: ok 7, falha_build 1
- jaguar2: ok 7, falha_build 1
- jaguar1: ok 7, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2494_0dc92ca1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>

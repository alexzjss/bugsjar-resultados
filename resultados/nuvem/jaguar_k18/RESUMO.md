# Lote jaguar_k18 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T22:56:26+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33343 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33343 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-20T23:57:52+00:00
```

Tempo de relógio: 1.02 h; 8 bugs; 7.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 1 | 1 | 0 | 0 | 1 | 30.6 | 1.02 |
| flink | 1 | 1 | 1 | 1 | 1 | 1 | 2.7 | 0.04 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 0 | 1.5 | 0.02 |
| maven | 2 | 2 | 2 | 2 | 2 | 0 | 1.0 | 0.03 |
| wicket | 2 | 1 | 1 | 1 | 1 | 1 | 0.4 | 0.01 |
| **total** | **8** | **6** | **6** | **5** | **5** | **3** | **8.5** | **1.14** |

## Status por ferramenta

- status: ok 6, falha_build 2
- jaguar2: ok 6, falha_build 2
- jaguar1: ok 5, sem_classes 2, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1514_fb25913c` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>javax.ws.rs</groupId>
- `bugs-dot-jar_ACCUMULO-189_6dbbdc21` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-172_99e22ce4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

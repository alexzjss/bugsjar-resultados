# Lote jaguar_k17 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:13:55+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33131 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33131 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:16:39+00:00
```

Tempo de relógio: 1.05 h; 8 bugs; 7.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 0 | 0 | 0 | 60.5 | 1.01 |
| commons-math | 2 | 2 | 2 | 2 | 2 | 2 | 4.9 | 0.16 |
| flink | 2 | 2 | 2 | 2 | 2 | 1 | 2.1 | 0.07 |
| maven | 2 | 2 | 2 | 2 | 2 | 0 | 0.5 | 0.02 |
| wicket | 1 | 1 | 1 | 1 | 1 | 1 | 0.6 | 0.01 |
| **total** | **8** | **8** | **8** | **7** | **7** | **4** | **9.5** | **1.27** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: ok 7, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-414_116d5928` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.

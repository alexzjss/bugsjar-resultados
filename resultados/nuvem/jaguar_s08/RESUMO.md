# Lote jaguar_s08 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T04:24:00+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42495 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42495 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T05:34:22+00:00
```

Tempo de relógio: 1.17 h; 6 bugs; 5.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| commons-math | 1 | 1 | 1 | 1 | 1 | 0 | 10.2 | 0.17 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 0 | 8.7 | 0.29 |
| logging-log4j2 | 1 | 0 | 0 | 0 | 0 | 0 | 60.1 | 1.00 |
| wicket | 2 | 2 | 2 | 2 | 2 | 0 | 6.6 | 0.22 |
| **total** | **6** | **5** | **5** | **5** | **5** | **0** | **16.8** | **1.68** |

## Status por ferramenta

- status: ok 5, timeout 1
- jaguar2: ok 5, timeout 1
- jaguar1: ok 5, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_LOG4J2-258_7b38965d` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer

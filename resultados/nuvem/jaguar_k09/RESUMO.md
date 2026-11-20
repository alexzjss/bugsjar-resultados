# Lote jaguar_k09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T22:56:01+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46505 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46505 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-20T23:57:05+00:00
```

Tempo de relógio: 1.02 h; 8 bugs; 7.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 0 | 0 | 1 | 61.0 | 1.02 |
| commons-math | 1 | 1 | 1 | 1 | 1 | 1 | 4.1 | 0.07 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.00 |
| logging-log4j2 | 2 | 2 | 1 | 2 | 1 | 0 | 0.7 | 0.02 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 1.1 | 0.04 |
| wicket | 1 | 1 | 1 | 1 | 1 | 0 | 0.8 | 0.01 |
| **total** | **8** | **8** | **7** | **7** | **6** | **3** | **8.7** | **1.16** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 7, sem_saida 1
- jaguar1: ok 7, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-776_dc9f23d9` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_LOG4J2-104_3b12e13d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.108 s <<< FAILURE! - in org.apache.logging.log4j.EventLoggerTest

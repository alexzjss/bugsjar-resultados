# Lote jaguar_u08 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:47:22+00:00
workers=3
nproc=4
Mem:              15           0          11           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44965 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44965 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T13:22:50+00:00
```

Tempo de relógio: 1.59 h; 9 bugs; 5.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 2 | 2 | 2 | 1 | 2.2 | 0.07 |
| flink | 2 | 2 | 2 | 2 | 2 | 1 | 2.6 | 0.09 |
| jackrabbit-oak | 2 | 2 | 1 | 2 | 1 | 1 | 47.7 | 1.59 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 0 | 2.6 | 0.13 |
| **total** | **9** | **9** | **8** | **9** | **8** | **3** | **12.5** | **1.88** |

## Status por ferramenta

- status: ok 9
- jaguar2: ok 8, sem_saida 1
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_OAK-1225_3535afe2` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 39.95 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest

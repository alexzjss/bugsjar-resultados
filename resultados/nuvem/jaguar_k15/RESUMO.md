# Lote jaguar_k15 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T23:41:26+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44293 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44293 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T00:41:53+00:00
```

Tempo de relógio: 1.01 h; 8 bugs; 7.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 0 | 0 | 0 | 60.4 | 1.01 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 1 | 0.7 | 0.01 |
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 0 | 1.0 | 0.02 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 1.0 | 0.03 |
| wicket | 3 | 1 | 1 | 1 | 1 | 0 | 0.6 | 0.03 |
| **total** | **8** | **6** | **5** | **5** | **4** | **3** | **8.2** | **1.10** |

## Status por ferramenta

- status: ok 6, falha_build 2
- jaguar2: ok 5, falha_build 2, sem_saida 1
- jaguar1: ok 5, sem_classes 2, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-795_9453bcfa` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_LOG4J2-763_b2ec5106` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.045 s <<< FAILURE! - in org.apache.logging.log4j.message.ObjectMessageTest
- `bugs-dot-jar_WICKET-1677_01a3dd66` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2060_0578d6ee` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

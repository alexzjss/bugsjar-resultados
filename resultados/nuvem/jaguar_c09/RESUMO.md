# Lote jaguar_c09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-04T23:13:54+00:00
workers=3
nproc=4
Mem:              15           0           3           0          12          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36741 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36741 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T00:15:03+00:00
```

Tempo de relógio: 1.02 h; 15 bugs; 14.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 3 | 2 | 2 | 2 | 22.1 | 1.10 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 6.0 | 0.10 |
| jackrabbit-oak | 5 | 4 | 4 | 4 | 4 | 3 | 2.1 | 0.17 |
| logging-log4j2 | 4 | 4 | 3 | 4 | 3 | 0 | 3.3 | 0.22 |
| wicket | 2 | 1 | 1 | 1 | 1 | 1 | 0.5 | 0.02 |
| **total** | **15** | **13** | **11** | **12** | **10** | **6** | **6.5** | **1.61** |

## Status por ferramenta

- status: ok 13, falha_build 2
- jaguar2: ok 11, sem_saida 2, falha_build 2
- jaguar1: ok 12, sem_classes 2, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-633_8dad5e0f` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2802_88a97768` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.459 s <<< FAILURE! - in org.apache.flink.streaming.api.streamtask.StreamIterationHeadTest
- `bugs-dot-jar_OAK-4431_7441a3d5` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Plugin org.jacoco:jacoco-maven-plugin:0.7.1.201405082137 or one of its dependencies could not be resolved:
- `bugs-dot-jar_LOG4J2-1061_86d8944f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.003 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_WICKET-16_3431e60d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

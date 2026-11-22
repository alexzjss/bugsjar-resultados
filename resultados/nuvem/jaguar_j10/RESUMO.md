# Lote jaguar_j10 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T08:09:45+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38147 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38147 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T08:09:46+00:00
```

Tempo de relógio: 0.00 h; 18 bugs; 64800.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 2 | 3 | 2 | 3 | 1.3 | 0.07 |
| commons-math | 4 | 4 | 4 | 4 | 4 | 4 | 4.7 | 0.31 |
| jackrabbit-oak | 3 | 3 | 2 | 3 | 2 | 1 | 3.2 | 0.16 |
| logging-log4j2 | 2 | 2 | 0 | 2 | 0 | 0 | 1.8 | 0.06 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.4 | 0.01 |
| wicket | 5 | 4 | 4 | 4 | 4 | 2 | 0.8 | 0.07 |
| **total** | **18** | **17** | **13** | **17** | **13** | **10** | **2.2** | **0.67** |

## Status por ferramenta

- status: ok 17, falha_build 1
- jaguar2: ok 13, sem_saida 4, falha_build 1
- jaguar1: ok 17, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2494_0dc92ca1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.012 s <<< FAILURE! - in org.apache.accumulo.core.util.StatTest
- `bugs-dot-jar_OAK-4066_9a109aa3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.209 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.SuggestionIntervalTest
- `bugs-dot-jar_LOG4J2-1061_86d8944f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.01 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-107_88641f49` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.042 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.RoutingAppenderTest
- `bugs-dot-jar_WICKET-128_7e1000dd` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

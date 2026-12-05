# Lote jaguar_c07 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-05T01:14:21+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46291 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46291 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T01:14:22+00:00
```

Tempo de relógio: 0.00 h; 12 bugs; 43200.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 4 | 3 | 3 | 1 | 35.6 | 2.37 |
| flink | 2 | 1 | 1 | 1 | 1 | 0 | 1.8 | 0.06 |
| jackrabbit-oak | 5 | 4 | 3 | 4 | 3 | 3 | 1.4 | 0.12 |
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 0 | 0.3 | 0.01 |
| **total** | **12** | **10** | **8** | **9** | **7** | **4** | **12.8** | **2.56** |

## Status por ferramenta

- status: ok 10, falha_build 2
- jaguar2: ok 8, falha_build 2, sem_saida 2
- jaguar1: ok 9, sem_classes 2, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-414_116d5928` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2484_d738430c` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal on project flink-java: Could not collect dependencies for project org.apache.flink:flink-java:jar:0.10-SNAPSHOT
- `bugs-dot-jar_OAK-1789_07646fba` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 8, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 4.206 s <<< FAILURE! - in org.apache.jackrabbit.oak.upgrade.RepositoryUpgradeTest
- `bugs-dot-jar_OAK-4397_e33516d5` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_LOG4J2-104_3b12e13d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.026 s <<< FAILURE! - in org.apache.logging.log4j.EventLoggerTest

# Lote jaguar_c04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-05T04:59:45+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37157 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37157 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T08:00:23+00:00
```

Tempo de relógio: 3.01 h; 15 bugs; 5.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 3 | 2 | 2 | 1 | 62.7 | 3.14 |
| flink | 2 | 2 | 1 | 2 | 1 | 0 | 8.8 | 0.29 |
| jackrabbit-oak | 6 | 5 | 4 | 5 | 4 | 2 | 2.4 | 0.24 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 1 | 3.8 | 0.19 |
| wicket | 1 | 1 | 1 | 1 | 1 | 1 | 2.9 | 0.05 |
| **total** | **15** | **14** | **12** | **13** | **11** | **5** | **15.6** | **3.90** |

## Status por ferramenta

- status: ok 14, falha_build 1
- jaguar2: ok 12, sem_saida 2, falha_build 1
- jaguar1: ok 13, timeout 1, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-218_15476a0d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.018 s <<< FAILURE! - in org.apache.flink.runtime.instance.InstanceConnectionInfoTest
- `bugs-dot-jar_OAK-2047_a0a495f0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 9, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 5.881 s <<< FAILURE! - in org.apache.jackrabbit.oak.upgrade.RepositoryUpgradeTest
- `bugs-dot-jar_OAK-4300_06c367af` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT

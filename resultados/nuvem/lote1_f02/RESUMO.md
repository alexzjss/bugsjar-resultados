# Lote lote1_f02 - resumo

```
inicio=2026-11-15T11:51:48+00:00
workers=4
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38893 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38893 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:06:06+00:00
```

Tempo de relógio: 1.24 h; 59 bugs; 47.6 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 256 | 0.14 |
| camel | 7 | 7 | 0 | 0 | 0 | 0 | 5 | 1331 | 2.59 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1505 | 0.42 |
| jackrabbit-oak | 20 | 16 | 4 | 0 | 0 | 0 | 6 | 279 | 1.55 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 46 | 0.01 |
| wicket | 28 | 6 | 22 | 0 | 0 | 0 | 2 | 33 | 0.26 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-3314_8fc7e7af` (timeout): 
- `bugs-dot-jar_OAK-1793_16225d51` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-4300_06c367af` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-531_90c45a02` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-644_55a4f738` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-1677_01a3dd66` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-208_b224bad8` (falha_build): [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2506_0f8a2990` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3065_b293b75c` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-3280_295e73bd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3510_292a2582` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3620_1a2bc1bc` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3767_84c3baac` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3885_beb9086d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4020_081cdeb2` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4119_bb7a6995` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4259_1f128536` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4338_9decad35` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4441_54c86ebb` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4520_ccb8fc9e` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4659_ccd74641` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4757_fd910746` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4877_6470c3f7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5071_6e794ad0` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5112_ed780cc7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5209_55eb5212` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5319_c863b032` (falha_build): [ERROR] COMPILATION ERROR :

## Bugs ok com falhas diferentes da referência


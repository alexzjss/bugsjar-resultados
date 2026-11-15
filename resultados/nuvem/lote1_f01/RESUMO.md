# Lote lote1_f01 - resumo

```
inicio=2026-11-15T11:51:21+00:00
workers=4
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43057 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43057 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:10:47+00:00
```

Tempo de relógio: 1.32 h; 58 bugs; 43.8 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 178 | 0.10 |
| camel | 6 | 5 | 0 | 1 | 0 | 0 | 2 | 1363 | 2.27 |
| flink | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 110 | 0.06 |
| jackrabbit-oak | 19 | 15 | 4 | 0 | 0 | 0 | 5 | 365 | 1.93 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 38 | 0.01 |
| wicket | 28 | 3 | 25 | 0 | 0 | 0 | 0 | 26 | 0.20 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-9673_7944093f` (timeout): 
- `bugs-dot-jar_OAK-1789_9f7c1df0` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-4420_d645112f` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-520_ec961a38` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-642_7a84b3a8` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-1619_b154d12f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2079_ceac38b1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2368_fae1601b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2993_0b4f78cc` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-3278_60d07288` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3455_f30bd1cb` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3618_fbfd17e6` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3764_48454f4d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3884_b772ff87` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4016_f1c9cef2` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4116_4624ab3d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4256_09166ea8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4323_e24874da` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-442_246d53c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-4520_b91154ea` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4658_ef3adb12` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4755_87ae870f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4841_ce172da8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5060_8e6a6ec5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5102_d110e307` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5204_9e6efa61` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5265_0eb596df` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5441_8ccb1f6d` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5505_6cceff44` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5578_5cdc1c8d` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.

## Bugs ok com falhas diferentes da referência


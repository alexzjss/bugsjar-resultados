# Lote lote1_f09 - resumo

```
inicio=2026-11-15T11:51:35+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40389 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40389 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:10:55+00:00
```

Tempo de relógio: 1.32 h; 57 bugs; 43.1 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 336 | 0.09 |
| camel | 5 | 4 | 0 | 1 | 0 | 0 | 2 | 1367 | 1.90 |
| flink | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 778 | 0.43 |
| jackrabbit-oak | 20 | 14 | 5 | 1 | 0 | 0 | 8 | 354 | 1.97 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 55 | 0.02 |
| wicket | 28 | 3 | 25 | 0 | 0 | 0 | 1 | 26 | 0.20 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-9666_da035952` (timeout): 
- `bugs-dot-jar_FLINK-3256_44061882` (timeout): 
- `bugs-dot-jar_OAK-1789_07646fba` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-185_7fe28a0e` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-3082_29e5b734` (timeout): 
- `bugs-dot-jar_OAK-4166_374e3f3d` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-499_61381ea2` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-614_6feacf6b` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-2060_0578d6ee` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2337_36a41358` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2900_0e70ce39` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3253_71b6e905` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3428_ffc0cae9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3603_aa1d177a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3719_5ad32df9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3861_d1e0e411` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4012_d35d2d85` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4105_64656c98` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4251_53bcb78d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4301_50b52742` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4391_5d64196a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4518_a88882f7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4610_b19a3d69` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4738_a7ce7f91` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4824_ad849602` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5043_2b1ce91d` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5086_ba516f02` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5176_34634266` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5251_6ce34ccf` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5418_e350f19e` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5497_724066f4` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5570_57d8f051` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-5989_a255bbca` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência


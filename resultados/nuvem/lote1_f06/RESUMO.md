# Lote lote1_f06 - resumo

```
inicio=2026-11-15T11:51:32+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33801 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33801 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:02:23+00:00
```

Tempo de relógio: 1.18 h; 57 bugs; 48.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 1 | 276 | 0.15 |
| camel | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 1330 | 1.85 |
| flink | 2 | 1 | 0 | 1 | 0 | 0 | 1 | 770 | 0.43 |
| jackrabbit-oak | 20 | 13 | 7 | 0 | 0 | 0 | 7 | 249 | 1.39 |
| wicket | 28 | 1 | 27 | 0 | 0 | 0 | 1 | 16 | 0.13 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-3107_937963e3` (timeout): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-135_438e31a7` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-2047_a0a495f0` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-238_24ce6788` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-278_db19e70f` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-478_a7f0e808` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-579_7d72e6ed` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-748_503451c1` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-1897_8ee095bf` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2261_089303f4` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2621_c849f986` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3196_f1c0f263` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3333_ddf7e8a2` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3563_c62b66c1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3702_a08562a7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3836_843b76b1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3989_6a8fc1cc` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4072_7d5b8645` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4173_84bbbf68` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-428_d906576c` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-4370_7ca927c1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4494_35843c19` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4594_556a2236` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4696_f5f802c5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4777_eccb3b11` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4988_a4a3a9a6` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5072_381b90fd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5147_184e51e9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5247_44a4132f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5398_19e7c1cd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5476_813d8bee` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5565_204849bc` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5662_9aec4f33` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-5728_3cc3fe95` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5968_8b7946d8` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência


# Lote lote1_f03 - resumo

```
inicio=2026-11-15T11:51:45+00:00
workers=4
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33555 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33555 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:06:52+00:00
```

Tempo de relógio: 1.25 h; 58 bugs; 46.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 312 | 0.17 |
| camel | 5 | 5 | 0 | 0 | 0 | 0 | 1 | 1294 | 1.80 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 1505 | 0.84 |
| jackrabbit-oak | 20 | 13 | 6 | 1 | 0 | 0 | 3 | 325 | 1.81 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 56 | 0.02 |
| wicket | 28 | 1 | 27 | 0 | 0 | 0 | 0 | 16 | 0.12 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-3011_5a86a0a1` (timeout): 
- `bugs-dot-jar_FLINK-3342_8e3e2f8f` (timeout): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-1186_52372042` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-1807_077efee5` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-1894_35562cce` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-remote-resources-plugin:1.4:process (default) on project oak-core: Failed to resolve dependencies for one or more projects in the reactor.
- `bugs-dot-jar_OAK-3333_194999ed` (timeout): 
- `bugs-dot-jar_OAK-4036_f4324736` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-537_a8493efc` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-678_6c54045d` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-16_6c5083b4` (falha_build): [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2172_ea4a3f8a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2552_12e1f39b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3076_d3dc9a50` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3297_71499e17` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3511_4a875f46` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3644_ab1856db` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3769_b4e9d426` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3906_aadaa4e9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4030_5f69685d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4121_8967eb2b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4260_925cae5c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4345_4f08e6f2` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4477_2624d2db` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4548_9a6a06be` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4664_2fcb3417` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4760_2f1ece4b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4923_d78132be` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5071_a2f848f2` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5114_518c933b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5226_8e518d88` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5326_ded3c583` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5447_2abc18f1` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5522_5b730c0b` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5603_240ab3c3` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-5712_145da021` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5964_86066852` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência


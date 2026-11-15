# Lote lote1_f07 - resumo

```
inicio=2026-11-15T11:51:36+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39645 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39645 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:07:44+00:00
```

Tempo de relógio: 1.27 h; 57 bugs; 44.9 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 1 | 312 | 0.17 |
| camel | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 1348 | 1.87 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 1506 | 0.84 |
| jackrabbit-oak | 20 | 14 | 6 | 0 | 0 | 0 | 7 | 301 | 1.67 |
| wicket | 28 | 1 | 27 | 0 | 0 | 0 | 1 | 19 | 0.15 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-3189_a5b05566` (timeout): 
- `bugs-dot-jar_FLINK-3684_e3759a5e` (timeout): [ERROR] [11/15/2026 12:45:28.954] [TestingActorSystem-akka.actor.default-dispatcher-5] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-2047_ca63fdf3` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-313_e115fd90` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-4359_002c5845` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-479_3270e761` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-606_f0fbacab` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-766_6fc5ea9d` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-1931_986848f7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2281_6e0b40bc` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2624_ef880545` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3197_be70e608` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3413_499a9c6b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3597_5e2c6702` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3713_e1168a57` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3838_97514205` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3998_b76f9c44` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4099_1dcaec98` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4184_a0150366` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4290_e1953357` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4379_7a162f77` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4509_b672cb2d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4594_5e1bf8d8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4715_4fc82e35` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4789_6f0863f4` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4997_ee02c883` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5082_217fbb3b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5157_961f2477` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5250_6122df49` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5400_6cefb9f8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5484_ecdfc124` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5565_44f4782a` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5686_8e794fc4` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5734_71674df5` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5980_294b0b2f` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência


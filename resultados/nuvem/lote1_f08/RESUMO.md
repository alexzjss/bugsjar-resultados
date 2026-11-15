# Lote lote1_f08 - resumo

```
inicio=2026-11-15T11:51:35+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39319 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39319 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:06:34+00:00
```

Tempo de relógio: 1.25 h; 57 bugs; 45.6 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 294 | 0.08 |
| camel | 5 | 4 | 0 | 1 | 0 | 0 | 2 | 1339 | 1.86 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 1506 | 0.84 |
| jackrabbit-oak | 20 | 16 | 3 | 1 | 0 | 0 | 8 | 322 | 1.79 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 26 | 0.01 |
| wicket | 28 | 2 | 26 | 0 | 0 | 0 | 0 | 18 | 0.14 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-9641_9a6e6d8a` (timeout): 
- `bugs-dot-jar_FLINK-3251_117ba95f` (timeout): 
- `bugs-dot-jar_FLINK-3740_f2f5bd5b` (timeout): [ERROR] [11/15/2026 12:44:33.960] [TestingActorSystem-akka.actor.default-dispatcher-3] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-3079_33c18762` (timeout): 
- `bugs-dot-jar_OAK-498_f2a2edec` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-612_df9e6913` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-782_45b110e1` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-2057_e2d88568` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2334_96330447` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2839_15477252` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3222_5729ed90` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3420_be97d017` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3598_7c364566` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3715_557de7bc` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3845_afc7034d` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4000_38e928c1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4102_e743fd7e` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4185_5fd03973` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4292_9cb617ae` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4384_614e3b50` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4511_4ee5ad1f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4597_9dab1bb5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4717_6a1b2f61` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4816_66bfc885` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5019_917dd2b5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5085_581c7306` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5165_0d4d1df7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5251_3d2393c7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5416_87fa630f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5486_a79ed51e` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5569_5efb8091` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5689_2ac29d30` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5981_eb125865` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência


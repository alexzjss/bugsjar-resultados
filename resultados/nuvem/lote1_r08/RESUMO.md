# Lote lote1_r08 - resumo

```
inicio=2026-11-15T14:55:16+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45127 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45127 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:42+00:00
```

Tempo de relógio: 1.07 h; 12 bugs; 11.2 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 65 | 0.02 |
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 31 | 0.01 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 3607 | 2.00 |
| jackrabbit-oak | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 368 | 0.10 |
| wicket | 7 | 6 | 1 | 0 | 0 | 0 | 2 | 87 | 0.17 |

## Bugs que não deram ok

- `bugs-dot-jar_ACCUMULO-412_be2fdba7` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_CAMEL-4011_cbffff59` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-1951_adb321d6` (timeout): 
- `bugs-dot-jar_FLINK-3513_d90672fd` (timeout): [ERROR] [11/15/2026 15:03:23.762] [TestingActorSystem-akka.actor.default-dispatcher-2] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-4351_59a83d23` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_WICKET-16_6c5083b4` (falha_build): [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

## Bugs ok com falhas diferentes da referência


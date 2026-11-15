# Lote lote1_r09 - resumo

```
inicio=2026-11-15T14:55:12+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34247 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34247 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:20+00:00
```

Tempo de relógio: 1.05 h; 12 bugs; 11.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 10 | 0.00 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 1 | 3605 | 2.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 172 | 0.10 |
| wicket | 7 | 6 | 1 | 0 | 0 | 0 | 4 | 65 | 0.13 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3276_205420e2` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_FLINK-1985_495a5c3c` (timeout): 
- `bugs-dot-jar_FLINK-3534_734ba01d` (timeout): [ERROR] [11/15/2026 15:01:25.123] [TestingActorSystem-akka.actor.default-dispatcher-5] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-1186_52372042` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-4359_002c5845` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_WICKET-208_b224bad8` (falha_build): [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

## Bugs ok com falhas diferentes da referência


# Lote lote1_f04 - resumo

```
inicio=2026-11-15T11:52:07+00:00
workers=4
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46049 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46049 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim_execucao_principal=2026-11-15T13:15:42+00:00
repeticao1=2026-11-15T13:15:53+00:00..13:21:35 (WICKET-5460/5546/5655 com reteste Maven 3.8)
repeticao2=2026-11-15T13:22:01+00:00..13:23:41 (WICKET-5655, 429 do Central na 1a)
repeticao3=2026-11-15T13:2x..13:24:17 (WICKET-5965 com -Dclirr.skip, rodar_bug.sh avulso)
extra=CAMEL-7418_cabee0e9 13:35..13:56 (pedido da coordenacao, fora da lista da frente; nao conta no tempo de relogio)
fim=2026-11-15T13:24:17+00:00
```

Tempo de relógio: 1.54 h; 58 bugs; 37.8 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 410 | 0.23 |
| camel | 6 | 5 | 0 | 1 | 0 | 0 | 0 | 1332 | 2.22 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 1505 | 0.84 |
| jackrabbit-oak | 20 | 14 | 5 | 1 | 0 | 0 | 5 | 364 | 2.02 |
| wicket | 28 | 7 | 21 | 0 | 0 | 0 | 1 | 37 | 0.29 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-9269_62b2042b` (timeout): 
- `bugs-dot-jar_FLINK-3011_a402002d` (timeout): 
- `bugs-dot-jar_FLINK-3513_d90672fd` (timeout): [ERROR] [11/15/2026 12:53:35.358] [TestingActorSystem-akka.actor.default-dispatcher-4] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-1250_0c3b3306` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-3110_d10362c0` (timeout): 
- `bugs-dot-jar_OAK-4351_59a83d23` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-4431_7441a3d5` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-546_428e32c6` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-738_8ed779dc` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-2181_d79d0192` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2569_9ced53a5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3098_1b7afefc` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3304_7e7ab76c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3520_d1b62639` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3646_12124902` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3834_30255f11` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3931_8fbdc68f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4038_f3d7565c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4138_7c89598a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4276_32c76c4a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4358_02ebc8ae` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4483_53442bb4` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4572_dfc56674` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4679_f3ec1503` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4766_cda34428` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4927_8c827e33` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5071_d3d42d42` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5131_4b7367ef` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5230_9c8f658a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5345_3fc7234e` (falha_build): [ERROR] COMPILATION ERROR :

## Bugs ok com falhas diferentes da referência


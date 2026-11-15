# Lote lote1_r17 - resumo

```
inicio=2026-11-15T14:55:42+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46321 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46321 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:17+00:00
```

Tempo de relógio: 1.04 h; 11 bugs; 10.5 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 67 | 0.02 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3606 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 26 | 0.01 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 2 | 58 | 0.11 |

## Bugs que não deram ok

- `bugs-dot-jar_ACCUMULO-366_db4a291f` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2658_ce68cbd9` (timeout): [ERROR] [11/15/2026 15:00:30.605] [TestingActorSystem-akka.actor.default-dispatcher-2] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-1250_0c3b3306` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-509_b896c926` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2065_9da430fb`: ausentes ['org.apache.wicket.markup.html.link.IndexedParamUrlCodingTest.testIndexedLink', 'org.apache.wicket.request.target.coding.IndexParamWithStatelessIFrameTest.testIndexedUrlMountedPageWithComponentThatUsesUrlForResourceListener', 'org.apache.wicket.request.target.coding.MixedParamUrlCodingStrategyTest.testAppendParametersAppendingStringBufferMap1', 'org.apache.wicket.request.target.coding.MixedParamUrlCodingStrategyTest.testAppendParametersAppendingStringBufferMap2', 'org.apache.wicket.request.target.coding.MixedParamUrlCodingStrategyTest.testAppendParametersAppendingStringBufferMap5'], extras ['.testAppendParametersAppendingStringBufferMap1', '.testAppendParametersAppendingStringBufferMap2', '.testAppendParametersAppendingStringBufferMap5', '.testAppendParametersAppendingStringBufferMap6', '.testIndexedLink']

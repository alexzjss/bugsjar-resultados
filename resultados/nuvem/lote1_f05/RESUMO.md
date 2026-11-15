# Lote lote1_f05 - resumo

```
inicio=2026-11-15T11:51:36+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35151 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35151 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:05:57+00:00
```

Tempo de relógio: 1.24 h; 57 bugs; 46.0 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 290 | 0.16 |
| camel | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 1318 | 1.83 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 1 | 1505 | 0.84 |
| jackrabbit-oak | 20 | 17 | 3 | 0 | 0 | 0 | 6 | 280 | 1.55 |
| wicket | 28 | 1 | 27 | 0 | 0 | 0 | 1 | 15 | 0.12 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-3052_8dc70f2e` (timeout): 
- `bugs-dot-jar_FLINK-3534_734ba01d` (timeout): [ERROR] [11/15/2026 12:43:53.637] [TestingActorSystem-akka.actor.default-dispatcher-2] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-1269_b8fe2ded` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-554_3f51fb09` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-740_35a7f014` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-1886_5226978a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2202_24ac1a35` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2609_7da4ad17` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3174_0cf14725` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3309_debca73b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3539_a4459ef4` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3647_1b57b51c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3834_747bccb5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3965_6051019b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4066_4d3d1f85` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4153_2737d7c7` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-428_4a6a573b` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-4365_1485a856` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4488_e6582c52` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4578_c66cf607` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4686_89184b79` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-4775_1ac05533` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4932_f20b2d70` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5071_faaae8d3` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5138_e8dab4a0` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5237_b61fe92c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5359_61122bab` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5466_c1c1f794` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5560_aa82ccfc` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5656_f539c18c` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5724_b92591f6` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5966_d547fcd4` (falha_build): [ERROR] Failed to execute goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check (clirr-check) on project wicket-util: Execution clirr-check of goal org.codehaus.mojo:clirr-maven-plugin:2.6.1:check fai

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_CAMEL-7568_b3377b16`: ausentes ['org.apache.camel.component.vm.VmMultipleConsumersMultipleContextTest.testVmMultipleConsumersMultipleContext'], extras ['org.apache.camel.UnitOfWorkSyncProcessTest.testUnitOfWorkSync', 'org.apache.camel.issues.OnCompletionIssueTest.testOnCompletionIssue', 'org.apache.camel.language.XPathRouteConcurrentBigTest.testConcurrent', 'org.apache.camel.processor.aggregator.AggregateTimeoutTest.testAggregateTimeout', 'org.apache.camel.processor.aggregator.OptimisticLockRetryPolicyTest.testExponentialBackOff']

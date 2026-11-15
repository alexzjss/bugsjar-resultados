# Lote lote1_r11 - resumo

```
inicio=2026-11-15T14:55:12+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38271 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38271 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:30+00:00
```

Tempo de relógio: 1.05 h; 12 bugs; 11.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 10 | 0.00 |
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 3606 | 2.00 |
| jackrabbit-oak | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 309 | 0.09 |
| wicket | 8 | 7 | 1 | 0 | 0 | 0 | 4 | 59 | 0.13 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3314_4badd9c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_FLINK-2109_d594d024` (timeout): 
- `bugs-dot-jar_FLINK-3740_f2f5bd5b` (timeout): [ERROR] [11/15/2026 15:01:55.280] [TestingActorSystem-akka.actor.default-dispatcher-3] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_OAK-4420_d645112f` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_WICKET-2993_0b4f78cc` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-1677_01a3dd66`: ausentes ['org.apache.wicket.markup.html.form.CheckGroupTest.testDisabledCheckGroup', 'org.apache.wicket.markup.html.form.CheckGroupTest.testRendering', 'org.apache.wicket.markup.html.form.RadioGroupTest.testDisabledRadioGroup', 'org.apache.wicket.markup.html.form.RadioGroupTest.testRadioGroupTestPage3', 'org.apache.wicket.markup.html.form.RadioGroupTest.testRendering'], extras ['.testDisabledCheckGroup', '.testDisabledRadioGroup', '.testRadioGroupTestPage3', '.testRendering']

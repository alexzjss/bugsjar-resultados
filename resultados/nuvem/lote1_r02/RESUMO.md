# Lote lote1_r02 - resumo

```
inicio=2026-11-15T14:54:54+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38287 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38287 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:02+00:00
```

Tempo de relógio: 1.07 h; 12 bugs; 11.2 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 764 | 0.42 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3604 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 28 | 0.02 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 1 | 88 | 0.17 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3757_c1b2f2f8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-3189_a5b05566` (timeout): 
- `bugs-dot-jar_OAK-238_24ce6788` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-740_35a7f014` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_CAMEL-9641_9a6e6d8a`: ausentes ['org.apache.camel.management.ManagedThrottlerTest.testThrottleAsyncVisableViaJmx'], extras ['org.apache.camel.UnitOfWorkSyncProcessTest.testUnitOfWorkSync', 'org.apache.camel.language.XPathRouteConcurrentBigTest.testConcurrent']
- `bugs-dot-jar_WICKET-2621_c849f986`: ausentes ['org.apache.wicket.FormDispatchEventTest.testDropDownEvent', 'org.apache.wicket.markup.html.form.DropDownChoiceTest.test_1979', 'org.apache.wicket.markup.html.form.FormComponentPanelProcessingTest.testProcessingOrder', 'org.apache.wicket.markup.html.form.FormSubmitTest.testAllFormsEnabledSubmitInnerForm', 'org.apache.wicket.markup.html.form.FormSubmitTest.testAllFormsEnabledSubmitMiddleForm'], extras ['.testAddBinaryFile', '.testAddFile', '.testAllFormsEnabledSubmitInnerForm', '.testAllFormsEnabledSubmitMiddleForm', '.testAllFormsEnabledSubmitOuterForm']

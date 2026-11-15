# Lote lote1_r25 - resumo

```
inicio=2026-11-15T14:55:43+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:45+00:00
```

Tempo de relógio: 1.05 h; 11 bugs; 10.5 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 27 | 0.01 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3607 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 28 | 0.02 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 3 | 72 | 0.14 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3531_41e4b5b9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2817_5dfc897b` (timeout): 
- `bugs-dot-jar_OAK-185_7fe28a0e` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-612_df9e6913` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2337_36a41358`: ausentes ['org.apache.wicket.util.lang.PropertyResolverTest.testGetIndexPropertyDirectly', 'org.apache.wicket.util.lang.PropertyResolverTest.testGetPropertyByNotExistingIndexArrayLookup', 'org.apache.wicket.util.lang.PropertyResolverTest.testGetPropertyByNotExistingIndexListLookup'], extras ['.testGetIndexPropertyDirectly', '.testGetPropertyByNotExistingIndexArrayLookup', '.testGetPropertyByNotExistingIndexListLookup']
- `bugs-dot-jar_WICKET-3510_292a2582`: ausentes ['org.apache.wicket.extensions.yui.calendar.DatePickerTest.testDifferentDateTimeZoneConversion'], extras ['org.apache.wicket.extensions.yui.calendar.DatePickerTest.test1', 'org.apache.wicket.markupFragments.MarkupFragmentTest.testPanelWithAutoComponent']

# Lote corr5_e_maven - resumo

```
inicio=2026-12-05T15:18:25+00:00
workers=2
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32935 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32935 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T15:28:02+00:00
```

Tempo de relógio: 0.16 h; 17 bugs; 106.1 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 39 | 0.01 |
| flink | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 214 | 0.06 |
| logging-log4j2 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 138 | 0.11 |
| wicket | 12 | 12 | 0 | 0 | 0 | 0 | 3 | 38 | 0.13 |

## Bugs que não deram ok


## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-1619_b154d12f`: ausentes ['org.apache.wicket.markup.html.list.PagedTableNavigatorTest.testPagedTable', 'org.apache.wicket.markup.html.list.PagedTableNavigatorWithLabelProviderTest.testPagedTable', 'org.apache.wicket.markup.html.list.PagedTableNavigatorWithMarginTest.testPagedTable', 'org.apache.wicket.markup.html.list.PagedTableTest.testPagedTable'], extras ['.testAjaxHeaderContribution', '.testBufferedExceptionErrorPage', '.testCircular', '.testDomReadyOrder', '.testDoubleAjaxHeaderContribution']
- `bugs-dot-jar_WICKET-2033_420ac965`: ausentes ['org.apache.wicket.ajax.form.AjaxFormSubmitTest.testEventJavaScriptEscaped'], extras ['.testEventJavaScriptEscaped']
- `bugs-dot-jar_WICKET-2202_24ac1a35`: ausentes ['org.apache.wicket.markup.html.form.validation.HomePageTest.testWithPanelAjax', 'org.apache.wicket.markup.html.form.validation.HomePageTest.testWithPanelForm'], extras ['.testWithPanelAjax', '.testWithPanelForm']
- `bugs-dot-jar_WICKET-2882_ebe56869`: ausentes ['org.apache.wicket.markup.html.internal.EnclosureTest.testRenderPage11'], extras ['.testRenderPage11']
- `bugs-dot-jar_WICKET-2961_3d8c9d75`: ausentes ['org.apache.wicket.ComponentInitializationTest.testAtomicity', 'org.apache.wicket.ComponentInitializationTest.testPageInitialization', 'org.apache.wicket.ComponentInitializationTest.testPropagation'], extras ['.testAtomicity', '.testPageInitialization', '.testPropagation']
- `bugs-dot-jar_WICKET-3510_292a2582`: ausentes ['org.apache.wicket.extensions.yui.calendar.DatePickerTest.testDifferentDateTimeZoneConversion'], extras ['org.apache.wicket.extensions.yui.calendar.DatePickerTest.test1', 'org.apache.wicket.markupFragments.MarkupFragmentTest.testPanelWithAutoComponent']

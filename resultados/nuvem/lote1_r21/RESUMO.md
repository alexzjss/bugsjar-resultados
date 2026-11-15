# Lote lote1_r21 - resumo

```
inicio=2026-11-15T14:55:40+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:58+00:00
```

Tempo de relógio: 1.05 h; 11 bugs; 10.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 30 | 0.01 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 3609 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 34 | 0.02 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 4 | 73 | 0.14 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3428_320545cd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2754_68912126` (timeout): 
- `bugs-dot-jar_OAK-1789_08ba79d4` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-546_428e32c6` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2202_24ac1a35`: ausentes ['org.apache.wicket.markup.html.form.validation.HomePageTest.testWithPanelAjax', 'org.apache.wicket.markup.html.form.validation.HomePageTest.testWithPanelForm'], extras ['.testWithPanelAjax', '.testWithPanelForm']

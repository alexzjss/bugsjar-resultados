# Lote lote1_r22 - resumo

```
inicio=2026-11-15T14:55:33+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35371 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35371 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:48+00:00
```

Tempo de relógio: 1.07 h; 11 bugs; 10.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 33 | 0.01 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3606 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 32 | 0.02 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 3 | 96 | 0.19 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3433_e76d23b0` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2763_af477563` (timeout): 
- `bugs-dot-jar_OAK-1789_9f7c1df0` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-554_3f51fb09` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2261_089303f4`: ausentes ['org.apache.wicket.ajax.form.OnChangeAjaxBehaviorTest.testAjaxSubmitWhileAnotherButtonIsNotVisible', 'org.apache.wicket.protocol.http.WebResponseExceptionsTest.testBufferedExceptionErrorPage', 'org.apache.wicket.protocol.http.WebResponseExceptionsTest.testExceptionErrorPage', 'org.apache.wicket.protocol.http.WebResponseExceptionsTest.testInternalErrorPage'], extras ['.testAjaxSubmitWhileAnotherButtonIsNotVisible', '.testBufferedExceptionErrorPage', '.testExceptionErrorPage', '.testInternalErrorPage']

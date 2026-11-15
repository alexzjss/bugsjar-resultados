# Lote lote1_r15 - resumo

```
inicio=2026-11-15T14:54:44+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40933 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40933 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:57:54+00:00
```

Tempo de relógio: 1.05 h; 12 bugs; 11.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 2 | 1 | 0 | 1 | 0 | 0 | 1 | 1854 | 1.03 |
| jackrabbit-oak | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 236 | 0.13 |
| wicket | 8 | 7 | 1 | 0 | 0 | 0 | 3 | 62 | 0.14 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-2484_d738430c` (timeout): 
- `bugs-dot-jar_OAK-498_f2a2edec` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-442_246d53c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2057_e2d88568`: ausentes ['org.apache.wicket.ajax.AjaxPreprocessingCallDecoratorTest.testDecorateOnFailureScript', 'org.apache.wicket.ajax.AjaxPreprocessingCallDecoratorTest.testDecorateOnSuccessScript', 'org.apache.wicket.ajax.AjaxPreprocessingCallDecoratorTest.testDecorateScript'], extras ['.testDecorateOnFailureScript', '.testDecorateOnSuccessScript', '.testDecorateScript']

# Lote lote1_r14 - resumo

```
inicio=2026-11-15T14:54:48+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40837 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40837 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:58:40+00:00
```

Tempo de relógio: 1.06 h; 12 bugs; 11.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| commons-math | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 112 | 0.03 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 3606 | 1.00 |
| jackrabbit-oak | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 353 | 0.20 |
| wicket | 8 | 7 | 1 | 0 | 0 | 0 | 4 | 70 | 0.15 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-2460_a17d4e82` (timeout): 
- `bugs-dot-jar_OAK-479_3270e761` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-428_d906576c` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-1931_986848f7`: ausentes ['org.apache.wicket.util.tester.FormTesterTest.testSubmitMultipartForm'], extras ['.testCircular', '.testSubmitMultipartForm']

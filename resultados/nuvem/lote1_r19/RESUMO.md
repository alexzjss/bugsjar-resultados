# Lote lote1_r19 - resumo

```
inicio=2026-11-15T14:55:42+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33031 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33031 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:11+00:00
```

Tempo de relógio: 1.06 h; 11 bugs; 10.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 30 | 0.01 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3609 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 24 | 0.01 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 3 | 82 | 0.16 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3394_18e1a142` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2713_63d9800e` (timeout): 
- `bugs-dot-jar_OAK-135_438e31a7` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-531_90c45a02` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2172_ea4a3f8a`: ausentes ['org.apache.wicket.PageParametersTest.testArray2', 'org.apache.wicket.util.value.ValueMapTest.testArray2'], extras ['.testArray2']

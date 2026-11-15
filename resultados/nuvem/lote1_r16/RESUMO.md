# Lote lote1_r16 - resumo

```
inicio=2026-11-15T14:55:41+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37307 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37307 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:32+00:00
```

Tempo de relógio: 1.06 h; 11 bugs; 10.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 3605 | 2.00 |
| jackrabbit-oak | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 212 | 0.12 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 4 | 81 | 0.16 |

## Bugs que não deram ok

- `bugs-dot-jar_FLINK-1922_ccd574a4` (timeout): 
- `bugs-dot-jar_FLINK-2515_06e2da35` (timeout): 
- `bugs-dot-jar_OAK-499_61381ea2` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2060_0578d6ee`: ausentes ['org.apache.wicket.util.string.JavascriptStripperTest.testDOSWICKET501', 'org.apache.wicket.util.string.JavascriptStripperTest.testMACWICKET501', 'org.apache.wicket.util.string.JavascriptStripperTest.testRegexp', 'org.apache.wicket.util.string.JavascriptStripperTest.testRegexp4', 'org.apache.wicket.util.string.JavascriptStripperTest.testUNIXWICKET501'], extras ['.testDOSWICKET501', '.testMACWICKET501', '.testRegexp', '.testRegexp4', '.testUNIXWICKET501']

# Lote lote1_r05 - resumo

```
inicio=2026-11-15T14:55:08+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45025 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45025 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T15:59:06+00:00
```

Tempo de relógio: 1.07 h; 12 bugs; 11.3 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 2 | 1 | 1 | 0 | 0 | 0 | 1 | 782 | 0.43 |
| flink | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 3607 | 1.00 |
| jackrabbit-oak | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 250 | 0.14 |
| wicket | 7 | 7 | 0 | 0 | 0 | 0 | 3 | 77 | 0.15 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-3791_52106681` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-3260_6968a57a` (timeout): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-4036_f4324736` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-782_45b110e1` (falha_build): [ERROR] There are test failures.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_WICKET-2900_0e70ce39`: ausentes ['org.apache.wicket.spring.SpringBeanLocatorTest.testEqualsAndHashcode', 'org.apache.wicket.spring.SpringBeanLocatorTest.testLookupByClass', 'org.apache.wicket.spring.SpringBeanLocatorTest.testLookupByClassAfterDeserialization', 'org.apache.wicket.spring.SpringBeanLocatorTest.testLookupByClassTooManyFound', 'org.apache.wicket.spring.injection.annot.AnnotProxyFieldValueFactoryTest.testCache'], extras ['.testCache', '.testEqualsAndHashcode', '.testFactory', '.testFilterPath1', '.testFilterPath2']

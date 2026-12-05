# Lote corr5_a - resumo

```
inicio=2026-12-05T13:07:21+00:00
workers=2
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37147 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37147 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T13:20:23+00:00
```

Tempo de relógio: 0.22 h; 8 bugs; 36.8 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 52 | 0.04 |
| jackrabbit-oak | 5 | 5 | 0 | 0 | 0 | 0 | 3 | 246 | 0.34 |

## Bugs que não deram ok


## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_OAK-4036_f4324736`: ausentes ['org.apache.jackrabbit.oak.jcr.query.MultiSessionQueryTest.testConcurrent', 'org.apache.jackrabbit.oak.jcr.query.QueryFulltextTest.testFulltext', 'org.apache.jackrabbit.oak.jcr.query.QueryFulltextTest.testFulltextRelativeProperty', 'org.apache.jackrabbit.oak.jcr.query.QueryFulltextTest.testScore', 'org.apache.jackrabbit.oak.jcr.query.QueryFulltextTest.testScoreWithOr'], extras ['org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexProviderServiceTest.preExtractedProviderBindBeforeActivate']

# Lote jaguar_w01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:01:25+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33099 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33099 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T06:01:44+00:00
```

Tempo de relógio: 2.01 h; 8 bugs; 4.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 8 | 3 | 5 | 0 | 4 | 30.9 | 4.13 |
| **total** | **8** | **8** | **3** | **5** | **0** | **4** | **30.9** | **4.13** |

## Status por ferramenta

- status: ok 8
- jaguar2: sem_saida 5, ok 3
- jaguar1: ok 5, timeout 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-151_b007b22e` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.037 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.CombinerTest
- `bugs-dot-jar_ACCUMULO-1544_0cf2ff72` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 9.643 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterTest
- `bugs-dot-jar_ACCUMULO-1730_872b6db3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 18, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 0.031 s <<< FAILURE! - in org.apache.accumulo.core.security.ColumnVisibilityTest
- `bugs-dot-jar_ACCUMULO-1732_941e3cb1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 75.383 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.AccumuloInputFormatTest
- `bugs-dot-jar_ACCUMULO-178_2f0643a9` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-178_efef09b0` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 4, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.760 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.FamilyIntersectingIteratorTest
- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 16.867 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest
- `bugs-dot-jar_ACCUMULO-1800_8ec4cb84` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 0, Errors: 10, Skipped: 0, Time elapsed: 6.399 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest

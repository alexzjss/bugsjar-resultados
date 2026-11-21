# Lote jaguar_u05 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:45:06+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36325 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36325 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:44:25+00:00
```

Tempo de relógio: 0.99 h; 9 bugs; 9.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 2 | 0 | 1 | 30.9 | 1.03 |
| flink | 2 | 2 | 0 | 2 | 0 | 1 | 9.6 | 0.32 |
| jackrabbit-oak | 2 | 2 | 1 | 2 | 1 | 0 | 19.0 | 0.63 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 0 | 4.2 | 0.21 |
| **total** | **9** | **9** | **4** | **9** | **4** | **2** | **14.6** | **2.19** |

## Status por ferramenta

- status: ok 9
- jaguar2: sem_saida 5, ok 4
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1732_941e3cb1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 71.534 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.AccumuloInputFormatTest
- `bugs-dot-jar_ACCUMULO-2857_9fcca2ed` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.151 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.ShellTest
- `bugs-dot-jar_FLINK-2412_a56aad74` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.047 s <<< FAILURE! - in org.apache.flink.runtime.io.network.partition.SpillableSubpartitionTest
- `bugs-dot-jar_FLINK-2734_8b40bb7a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.002 s <<< FAILURE! - in org.apache.flink.streaming.util.keys.ArrayKeySelectorTest
- `bugs-dot-jar_OAK-1093_d7f0f180` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 30, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 3.524 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest

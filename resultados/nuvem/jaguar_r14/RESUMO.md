# Lote jaguar_r14 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T01:58:30+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35193 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35193 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:02:28+00:00
```

Tempo de relógio: 0.07 h; 4 bugs; 60.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 0 | 4 | 0 | 2 | 2.4 | 0.16 |
| **total** | **4** | **4** | **0** | **4** | **0** | **2** | **2.4** | **0.16** |

## Status por ferramenta

- status: ok 4
- jaguar2: sem_saida 4
- jaguar1: ok 4

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2928_f99b5654` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 12, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.003 s <<< FAILURE! - in org.apache.accumulo.core.client.BatchWriterConfigTest
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.048 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_ACCUMULO-3150_72fd6bec` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 9.538 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterTest
- `bugs-dot-jar_ACCUMULO-3229_891584fb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.118 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.ShellTest

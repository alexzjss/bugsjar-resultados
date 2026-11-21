# Lote jaguar_u09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:43:32+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33287 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33287 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:20:17+00:00
```

Tempo de relógio: 0.61 h; 8 bugs; 13.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 0 | 3 | 0 | 3 | 3.2 | 0.16 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 3.3 | 0.05 |
| jackrabbit-oak | 3 | 3 | 2 | 3 | 2 | 2 | 14.4 | 0.72 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 0.9 | 0.01 |
| **total** | **8** | **8** | **3** | **8** | **3** | **5** | **7.1** | **0.95** |

## Status por ferramenta

- status: ok 8
- jaguar2: sem_saida 5, ok 3
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2487_f2920c26` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 20, Failures: 3, Errors: 2, Skipped: 0, Time elapsed: 0.037 s <<< FAILURE! - in org.apache.accumulo.core.data.ValueTest
- `bugs-dot-jar_ACCUMULO-2748_ff8c2383` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.129 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.ShellTest
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.009 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_FLINK-2074_6bc6dbec` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.016 s <<< FAILURE! - in org.apache.flink.streaming.api.windowing.windowbuffer.SlidingTimePreReducerTest
- `bugs-dot-jar_OAK-3897_94c6c575` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 2, Skipped: 0, Time elapsed: 0.043 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.DocumentMKResetTest

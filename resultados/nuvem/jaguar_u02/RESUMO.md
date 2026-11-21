# Lote jaguar_u02 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T13:43:57+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40743 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40743 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T13:58:20+00:00
```

Tempo de relógio: 0.24 h; 9 bugs; 37.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 0 | 3 | 0 | 0 | 3.3 | 0.17 |
| flink | 3 | 3 | 1 | 3 | 1 | 2 | 10.3 | 0.52 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 1 | 9.1 | 0.15 |
| logging-log4j2 | 2 | 2 | 2 | 2 | 2 | 0 | 2.2 | 0.07 |
| **total** | **9** | **9** | **4** | **9** | **4** | **3** | **6.0** | **0.91** |

## Status por ferramenta

- status: ok 9
- jaguar2: sem_saida 5, ok 4
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 28.227 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest
- `bugs-dot-jar_ACCUMULO-2742_1f7dd2d5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.004 s <<< FAILURE! - in org.apache.accumulo.core.util.format.ShardedTableDistributionFormatterTest
- `bugs-dot-jar_ACCUMULO-3897_699b8bf0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.317 s <<< FAILURE! - in org.apache.accumulo.master.tableOps.ShutdownTServerTest
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.flink.runtime.instance.InstanceConnectionInfoTest
- `bugs-dot-jar_FLINK-2484_d738430c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 10, Errors: 0, Skipped: 0, Time elapsed: 0.037 s <<< FAILURE! - in org.apache.flink.streaming.runtime.io.BarrierBufferTest

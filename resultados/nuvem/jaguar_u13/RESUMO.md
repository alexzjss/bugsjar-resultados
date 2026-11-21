# Lote jaguar_u13 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:46:41+00:00
workers=3
nproc=4
Mem:              15           0          12           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42771 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42771 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T11:58:05+00:00
```

Tempo de relógio: 0.19 h; 8 bugs; 42.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 3 | 3 | 3 | 0 | 1.6 | 0.08 |
| flink | 3 | 3 | 0 | 3 | 0 | 2 | 6.1 | 0.31 |
| logging-log4j2 | 2 | 2 | 0 | 2 | 0 | 0 | 1.4 | 0.05 |
| **total** | **8** | **8** | **3** | **8** | **3** | **2** | **3.2** | **0.43** |

## Status por ferramenta

- status: ok 8
- jaguar2: sem_saida 5, ok 3
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-1496_0a4c7694` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.376 s <<< FAILURE! - in org.apache.flink.runtime.io.network.api.reader.BufferReaderTest
- `bugs-dot-jar_FLINK-3052_8dc70f2e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 9, Failures: 2, Errors: 1, Skipped: 0, Time elapsed: 0.184 s <<< FAILURE! - in org.apache.flink.optimizer.IterationsCompilerTest
- `bugs-dot-jar_FLINK-3740_f2f5bd5b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 1, Errors: 3, Skipped: 0, Time elapsed: 0.088 s <<< FAILURE! - in org.apache.flink.streaming.runtime.operators.windowing.WindowOperatorTest
- `bugs-dot-jar_LOG4J2-1058_c8fd3c53` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.009 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-793_73400bfb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 12, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.618 s <<< FAILURE! - in org.apache.logging.slf4j.LoggerTest

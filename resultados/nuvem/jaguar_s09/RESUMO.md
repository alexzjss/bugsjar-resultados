# Lote jaguar_s09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T04:24:05+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34727 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34727 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T05:29:18+00:00
```

Tempo de relógio: 1.09 h; 6 bugs; 5.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| commons-math | 1 | 1 | 1 | 1 | 1 | 0 | 12.1 | 0.20 |
| flink | 1 | 1 | 0 | 1 | 0 | 1 | 4.6 | 0.08 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 1 | 6.7 | 0.11 |
| logging-log4j2 | 1 | 0 | 0 | 0 | 0 | 0 | 60.1 | 1.00 |
| wicket | 2 | 2 | 2 | 2 | 2 | 1 | 6.2 | 0.21 |
| **total** | **6** | **5** | **4** | **5** | **4** | **3** | **16.0** | **1.60** |

## Status por ferramenta

- status: ok 5, timeout 1
- jaguar2: ok 4, sem_saida 1, timeout 1
- jaguar1: ok 5, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-3740_f2f5bd5b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 11, Failures: 1, Errors: 3, Skipped: 0, Time elapsed: 0.053 s <<< FAILURE! - in org.apache.flink.streaming.runtime.operators.windowing.WindowOperatorTest
- `bugs-dot-jar_LOG4J2-260_9d817953` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer

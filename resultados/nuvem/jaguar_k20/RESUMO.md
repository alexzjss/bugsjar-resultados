# Lote jaguar_k20 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T22:56:23+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43387 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43387 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-20T23:58:06+00:00
```

Tempo de relógio: 1.03 h; 8 bugs; 7.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 0 | 0 | 1 | 60.7 | 1.01 |
| commons-math | 1 | 1 | 1 | 1 | 1 | 1 | 4.1 | 0.07 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 2.8 | 0.05 |
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 1 | 0.6 | 0.01 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 0.4 | 0.01 |
| wicket | 2 | 2 | 2 | 2 | 2 | 0 | 0.8 | 0.03 |
| **total** | **8** | **8** | **6** | **7** | **5** | **5** | **8.8** | **1.18** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 6, sem_saida 2
- jaguar1: ok 7, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-178_efef09b0` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 4, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 1.386 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.FamilyIntersectingIteratorTest
- `bugs-dot-jar_FLINK-3267_ed3810b1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.256 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.runtime.kryo.KryoGenericTypeSerializerTest
- `bugs-dot-jar_LOG4J2-56_3eb44094` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.03 s <<< FAILURE! - in org.apache.logging.log4j.LevelTest

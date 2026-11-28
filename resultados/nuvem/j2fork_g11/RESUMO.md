# Lote j2fork_g11 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:42+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44101 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44101 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T01:35:48+00:00
```

Tempo de relógio: 1.99 h; 27 bugs; 13.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 1 | 1 | 1 | 1 | 1.4 | 0.05 |
| camel | 3 | 3 | 2 | 3 | 3 | 0 | 62.6 | 3.13 |
| commons-math | 2 | 2 | 2 | 2 | 2 | 1 | 17.8 | 0.59 |
| flink | 4 | 4 | 3 | 4 | 3 | 2 | 3.2 | 0.21 |
| jackrabbit-oak | 5 | 5 | 5 | 5 | 5 | 0 | 12.2 | 1.02 |
| logging-log4j2 | 3 | 3 | 2 | 3 | 3 | 1 | 2.7 | 0.13 |
| wicket | 8 | 8 | 8 | 8 | 8 | 3 | 4.8 | 0.65 |
| **total** | **27** | **27** | **23** | **26** | **25** | **8** | **12.9** | **5.78** |

## Status por ferramenta

- status: ok 27
- jaguar2: ok 23, sem_saida 4
- matriz: ok 26, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-3229_891584fb` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.197 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_CAMEL-9444_baece126` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.64 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-1978_0078c44e` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.314 s <<< FAILURE! - in org.apache.flink.api.java.operator.FirstNOperatorTest
- `bugs-dot-jar_LOG4J2-104_3b12e13d` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.376 s <<< FAILURE! - in org.apache.logging.log4j.EventLoggerTest

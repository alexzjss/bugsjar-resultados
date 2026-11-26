# Lote j2fork_g25 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T07:07:26+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38739 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38739 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T08:32:04+00:00
```

Tempo de relógio: 1.41 h; 28 bugs; 19.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 1 | 1 | 1 | 1 | 2.4 | 0.08 |
| camel | 3 | 3 | 3 | 3 | 3 | 1 | 40.8 | 2.04 |
| commons-math | 4 | 4 | 4 | 4 | 4 | 4 | 5.3 | 0.35 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 1.5 | 0.03 |
| jackrabbit-oak | 5 | 5 | 5 | 5 | 5 | 2 | 7.1 | 0.59 |
| logging-log4j2 | 5 | 5 | 3 | 4 | 3 | 0 | 4.6 | 0.38 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 0.6 | 0.02 |
| wicket | 6 | 6 | 6 | 6 | 6 | 4 | 5.3 | 0.53 |
| **total** | **28** | **28** | **25** | **26** | **25** | **14** | **8.6** | **4.01** |

## Status por ferramenta

- status: ok 28
- jaguar2: ok 25, sem_saida 3
- matriz: ok 26, sem_matriz 2

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-3897_699b8bf0` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 1, Errors: 1, Skipped: 0, Time elapsed: 0.449 s <<< FAILURE! - in org.apache.accumulo.master.tableOps.ShutdownTServerTest
- `bugs-dot-jar_LOG4J2-1099_3f41ff48` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 1.183 s <<< FAILURE! - in Test mechanism
- `bugs-dot-jar_LOG4J2-1372_ffedf33f` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.691 s <<< FAILURE! - in org.apache.logging.log4j.MarkerMixInXmlTest

# Lote j2fork_g02 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:44+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43911 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T04:25:52+00:00
```

Tempo de relógio: 4.82 h; 27 bugs; 5.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 0 | 0 | 0 | 0 | 0.7 | 0.01 |
| camel | 3 | 3 | 3 | 3 | 3 | 2 | 42.0 | 2.10 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 1 | 27.1 | 1.36 |
| flink | 3 | 3 | 1 | 3 | 1 | 1 | 3.3 | 0.16 |
| jackrabbit-oak | 6 | 6 | 5 | 6 | 6 | 3 | 5.5 | 0.55 |
| logging-log4j2 | 4 | 2 | 2 | 4 | 4 | 1 | 60.5 | 4.03 |
| maven | 1 | 1 | 1 | 1 | 1 | 1 | 0.7 | 0.01 |
| wicket | 6 | 6 | 6 | 6 | 6 | 5 | 3.9 | 0.39 |
| **total** | **27** | **25** | **21** | **26** | **24** | **14** | **19.1** | **8.61** |

## Status por ferramenta

- status: ok 25, timeout 2
- jaguar2: ok 21, sem_saida 4, timeout 2
- matriz: ok 26, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2544_7ec60f1b` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.114 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_FLINK-2707_3e233a38` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 1.202 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_FLINK-3314_8fc7e7af` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.847 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_OAK-3510_01f5a26f` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.318 s <<< FAILURE! - in org.apache.jackrabbit.oak.spi.security.authentication.external.ExternalIdentityRef
- `bugs-dot-jar_LOG4J2-378_ef8517e4` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-470_50340d0c` maven=timeout jaguar2=timeout matriz=ok: 

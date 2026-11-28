# Lote j2fork_g20 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:25+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46055 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46055 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:54:19+00:00
```

Tempo de relógio: 1.80 h; 26 bugs; 14.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 4 | 4 | 4 | 4 | 4 | 1 | 42.4 | 2.82 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 4 | 14.9 | 1.49 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 9.5 | 0.16 |
| jackrabbit-oak | 4 | 4 | 4 | 4 | 4 | 2 | 3.2 | 0.21 |
| logging-log4j2 | 2 | 2 | 1 | 2 | 1 | 0 | 3.3 | 0.11 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.01 |
| wicket | 8 | 6 | 6 | 6 | 6 | 2 | 4.0 | 0.53 |
| **total** | **26** | **24** | **22** | **24** | **22** | **9** | **12.3** | **5.33** |

## Status por ferramenta

- status: ok 24, falha_build 2
- jaguar2: ok 22, sem_saida 2, falha_build 2
- matriz: ok 24, falha_build 2

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_FLINK-2109_d594d024` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 1.129 s <<< FAILURE! - in org.apache.flink.runtime.util.DataInputOutputSerializerTest
- `bugs-dot-jar_LOG4J2-793_73400bfb` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 12, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.914 s <<< FAILURE! - in org.apache.logging.slf4j.LoggerTest
- `bugs-dot-jar_WICKET-1897_8ee095bf` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2368_fae1601b` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

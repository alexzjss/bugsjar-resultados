# Lote j2fork_g04 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:37+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40707 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40707 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T02:52:17+00:00
```

Tempo de relógio: 3.26 h; 28 bugs; 8.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.01 |
| camel | 3 | 2 | 2 | 2 | 2 | 1 | 28.8 | 1.44 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 1 | 18.0 | 0.90 |
| flink | 3 | 3 | 2 | 3 | 2 | 0 | 0.8 | 0.04 |
| jackrabbit-oak | 8 | 8 | 8 | 8 | 8 | 4 | 9.9 | 1.32 |
| logging-log4j2 | 2 | 1 | 1 | 2 | 2 | 0 | 60.2 | 2.01 |
| maven | 2 | 2 | 2 | 2 | 2 | 1 | 0.5 | 0.02 |
| wicket | 6 | 6 | 6 | 6 | 6 | 1 | 4.8 | 0.48 |
| **total** | **28** | **26** | **25** | **27** | **26** | **8** | **13.3** | **6.22** |

## Status por ferramenta

- status: ok 26, falha_build 1, timeout 1
- jaguar2: ok 25, falha_build 1, sem_saida 1, timeout 1
- matriz: ok 27, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_CAMEL-4011_cbffff59` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2437_a41bc8cc` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.336 s <<< FAILURE! - in org.apache.flink.api.java.operator.FirstNOperatorTest
- `bugs-dot-jar_LOG4J2-143_1461f1f6` maven=timeout jaguar2=timeout matriz=ok: 

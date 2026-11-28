# Lote j2fork_g15 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:32+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43445 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43445 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:37:24+00:00
```

Tempo de relógio: 1.51 h; 26 bugs; 17.2 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 1 | 1 | 1 | 1 | 1.9 | 0.10 |
| camel | 4 | 3 | 3 | 3 | 3 | 0 | 32.8 | 2.18 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 2 | 16.6 | 1.39 |
| flink | 2 | 2 | 1 | 2 | 1 | 1 | 1.6 | 0.05 |
| jackrabbit-oak | 2 | 1 | 1 | 1 | 1 | 0 | 1.0 | 0.03 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 6.0 | 0.10 |
| maven | 2 | 2 | 2 | 2 | 2 | 2 | 0.4 | 0.01 |
| wicket | 7 | 7 | 7 | 7 | 7 | 3 | 5.5 | 0.64 |
| **total** | **26** | **24** | **21** | **22** | **21** | **9** | **10.4** | **4.51** |

## Status por ferramenta

- status: ok 24, falha_build 2
- jaguar2: ok 21, sem_saida 3, falha_build 2
- matriz: ok 22, sem_matriz 2, falha_build 2

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2494_0dc92ca1` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.175 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-3408_81d25bc2` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 1, Errors: 1, Skipped: 0, Time elapsed: 0.17 s <<< FAILURE! - in org.apache.accumulo.monitor.util.celltypes.PreciseNumberTypeTest
- `bugs-dot-jar_CAMEL-3878_b9094cb5` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_FLINK-2800_b654e989` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.359 s <<< FAILURE! - in org.apache.flink.api.java.operator.FirstNOperatorTest
- `bugs-dot-jar_OAK-546_428e32c6` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT

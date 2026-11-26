# Lote j2fork_g14 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:33+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33869 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33869 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:31:12+00:00
```

Tempo de relógio: 1.41 h; 27 bugs; 19.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 3 | 3 | 3 | 1 | 2.6 | 0.17 |
| camel | 3 | 2 | 2 | 2 | 2 | 1 | 24.3 | 1.21 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 3 | 8.7 | 0.44 |
| flink | 2 | 2 | 2 | 2 | 2 | 2 | 5.6 | 0.19 |
| jackrabbit-oak | 7 | 7 | 7 | 7 | 6 | 2 | 14.1 | 1.64 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 1 | 0.3 | 0.01 |
| wicket | 7 | 7 | 7 | 7 | 7 | 6 | 4.5 | 0.53 |
| **total** | **27** | **26** | **25** | **25** | **24** | **16** | **9.3** | **4.18** |

## Status por ferramenta

- status: ok 26, falha_build 1
- jaguar2: ok 25, sem_saida 1, falha_build 1
- matriz: ok 25, sem_matriz 1, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2520_a64151e6` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.207 s <<< FAILURE! - in org.apache.accumulo.gc.GarbageCollectionTest
- `bugs-dot-jar_CAMEL-3531_41e4b5b9` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

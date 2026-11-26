# Lote j2fork_g22 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:25+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42813 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42813 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T06:36:45+00:00
```

Tempo de relógio: 1.51 h; 27 bugs; 17.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 1 | 1 | 1 | 1 | 1 | 1.9 | 0.06 |
| camel | 3 | 3 | 3 | 3 | 3 | 0 | 42.9 | 2.14 |
| commons-math | 4 | 4 | 4 | 4 | 4 | 0 | 18.7 | 1.25 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 3.4 | 0.06 |
| jackrabbit-oak | 5 | 4 | 4 | 4 | 4 | 4 | 4.8 | 0.40 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 0.8 | 0.01 |
| maven | 3 | 3 | 3 | 3 | 3 | 2 | 0.7 | 0.03 |
| wicket | 8 | 6 | 6 | 6 | 6 | 5 | 3.4 | 0.45 |
| **total** | **27** | **23** | **23** | **23** | **23** | **12** | **9.8** | **4.41** |

## Status por ferramenta

- status: ok 23, falha_build 4
- jaguar2: ok 23, falha_build 3, sem_saida 1
- matriz: ok 23, falha_build 3, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.138 s <<< FAILURE! - in org.apache.accumulo.server.ServerOptsTest
- `bugs-dot-jar_OAK-4351_59a83d23` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_WICKET-2181_d79d0192` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2882_ebe56869` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

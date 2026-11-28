# Lote j2fork_g01 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:38+00:00
workers=3
nproc=4
Mem:              15           0          14           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41069 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41069 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T04:13:26+00:00
```

Tempo de relógio: 4.61 h; 28 bugs; 6.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 1.3 | 0.04 |
| camel | 3 | 3 | 3 | 3 | 3 | 2 | 35.1 | 1.76 |
| commons-math | 6 | 6 | 6 | 6 | 6 | 4 | 7.5 | 0.75 |
| jackrabbit-oak | 6 | 5 | 5 | 5 | 5 | 2 | 6.2 | 0.62 |
| logging-log4j2 | 5 | 3 | 2 | 5 | 5 | 2 | 48.2 | 4.02 |
| maven | 1 | 1 | 1 | 1 | 1 | 1 | 0.7 | 0.01 |
| wicket | 5 | 5 | 5 | 5 | 5 | 2 | 4.7 | 0.39 |
| **total** | **28** | **25** | **22** | **25** | **25** | **13** | **16.3** | **7.59** |

## Status por ferramenta

- status: ok 25, timeout 2, falha_build 1
- jaguar2: ok 22, sem_saida 3, timeout 2, falha_build 1
- matriz: ok 25, sem_matriz 2, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2742_1f7dd2d5` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.228 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.119 s <<< FAILURE! - in org.apache.accumulo.server.ServerOptsTest
- `bugs-dot-jar_OAK-642_7a84b3a8` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-258_7b38965d` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-293_ca59ece6` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-56_3eb44094` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.017 s <<< FAILURE! - in org.apache.logging.log4j.LevelTest

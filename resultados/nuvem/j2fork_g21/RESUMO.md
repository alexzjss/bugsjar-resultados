# Lote j2fork_g21 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T05:06:28+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33529 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33529 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T07:43:07+00:00
```

Tempo de relógio: 2.61 h; 27 bugs; 10.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 1 | 1.8 | 0.03 |
| camel | 3 | 2 | 2 | 2 | 2 | 0 | 30.3 | 1.51 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 0 | 17.1 | 0.85 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 9.0 | 0.15 |
| jackrabbit-oak | 7 | 5 | 5 | 5 | 5 | 4 | 7.4 | 0.86 |
| logging-log4j2 | 3 | 2 | 1 | 2 | 2 | 0 | 42.3 | 2.11 |
| wicket | 9 | 7 | 7 | 7 | 7 | 5 | 3.1 | 0.47 |
| **total** | **27** | **21** | **20** | **21** | **21** | **10** | **13.3** | **5.99** |

## Status por ferramenta

- status: ok 21, falha_build 5, timeout 1
- jaguar2: ok 20, falha_build 5, sem_saida 1, timeout 1
- matriz: ok 21, falha_build 5, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_CAMEL-3847_de9399f3` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_OAK-499_61381ea2` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_OAK-612_df9e6913` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-1402_7792679c` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.535 s <<< FAILURE! - in org.apache.logging.log4j.MarkerMixInXmlTest
- `bugs-dot-jar_LOG4J2-492_24a3bed4` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-2065_9da430fb` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2337_36a41358` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

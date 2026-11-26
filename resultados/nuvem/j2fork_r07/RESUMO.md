# Lote j2fork_r07 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-26T15:19:38+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33083 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33083 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T19:20:09+00:00
```

Tempo de relógio: 4.01 h; 18 bugs; 4.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 0 | 0 | 0 | 0 | 0.9 | 0.02 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 5 | 10.1 | 0.84 |
| flink | 2 | 2 | 1 | 2 | 1 | 0 | 28.3 | 0.94 |
| jackrabbit-oak | 2 | 1 | 1 | 1 | 1 | 0 | 0.9 | 0.03 |
| logging-log4j2 | 2 | 0 | 0 | 2 | 2 | 1 | 120.3 | 4.01 |
| wicket | 6 | 5 | 5 | 6 | 5 | 4 | 2.9 | 0.29 |
| **total** | **18** | **14** | **12** | **16** | **14** | **10** | **20.4** | **6.13** |

## Status por ferramenta

- status: ok 14, falha_build 2, timeout 2
- jaguar2: ok 12, sem_saida 3, timeout 2, falha_build 1
- matriz: ok 16, sem_matriz 1, falha_build 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-1730_872b6db3` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.1 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 0.799 s <<< FAILURE! - in org.apache.flink.runtime.types.StringRecordTest
- `bugs-dot-jar_OAK-621_00b4b8a0` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-293_25cb587a` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-385_7c2ce5cf` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-5662_9aec4f33` maven=falha_build jaguar2=sem_saida matriz=ok: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.22.2:test (default-test) on project wicket-spring: Execution default-test of goal org.apache.maven.p

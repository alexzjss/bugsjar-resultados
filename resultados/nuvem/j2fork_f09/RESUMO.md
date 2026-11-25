# Lote j2fork_f09 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T00:15:29+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46135 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46135 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T05:15:39+00:00
```

Tempo de relógio: 5.00 h; 57 bugs; 11.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 5 | 4 | 4 | 4 | 3 | 3.2 | 0.27 |
| camel | 6 | 6 | 6 | 6 | 6 | 3 | 39.4 | 3.94 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 2 | 15.8 | 1.31 |
| flink | 4 | 4 | 0 | 4 | 0 | 3 | 3.8 | 0.25 |
| jackrabbit-oak | 18 | 14 | 14 | 14 | 14 | 5 | 6.5 | 1.96 |
| logging-log4j2 | 3 | 2 | 2 | 3 | 3 | 0 | 100.7 | 5.03 |
| maven | 5 | 5 | 5 | 5 | 5 | 2 | 0.7 | 0.06 |
| wicket | 11 | 10 | 10 | 10 | 10 | 5 | 3.5 | 0.65 |
| **total** | **57** | **51** | **46** | **51** | **47** | **23** | **14.2** | **13.47** |

## Status por ferramenta

- status: ok 51, falha_build 5, timeout 1
- jaguar2: ok 46, sem_saida 5, falha_build 5, timeout 1
- matriz: ok 51, falha_build 5, sem_matriz 1

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-3474_cfb832a1` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 8.661 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest
- `bugs-dot-jar_FLINK-1930_4dbf030a` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 1.337 s <<< FAILURE! - in org.apache.flink.runtime.util.DataInputOutputSerializerTest
- `bugs-dot-jar_FLINK-1951_adb321d6` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.47 s <<< FAILURE! - in org.apache.flink.optimizer.WorksetIterationCornerCasesTest
- `bugs-dot-jar_FLINK-2484_d738430c` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.242 s <<< FAILURE! - in org.apache.flink.streaming.util.FieldAccessorTest
- `bugs-dot-jar_FLINK-3684_e3759a5e` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 2, Errors: 2, Skipped: 0, Time elapsed: 0.936 s <<< FAILURE! - in org.apache.flink.cep.operator.CEPOperatorTest
- `bugs-dot-jar_OAK-278_db19e70f` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.5-SNAPSHOT
- `bugs-dot-jar_OAK-313_e115fd90` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.5-SNAPSHOT
- `bugs-dot-jar_OAK-4300_06c367af` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-579_7d72e6ed` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_LOG4J2-359_1df1db27` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-208_b224bad8` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @

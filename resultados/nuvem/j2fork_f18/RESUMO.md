# Lote j2fork_f18 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T01:45:09+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41635 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41635 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T03:24:51+00:00
```

Tempo de relógio: 1.66 h; 59 bugs; 35.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 1 | 1 | 1 | 1 | 2.6 | 0.17 |
| camel | 8 | 7 | 6 | 7 | 7 | 1 | 42.7 | 5.69 |
| commons-math | 10 | 10 | 10 | 10 | 10 | 4 | 16.4 | 2.74 |
| flink | 4 | 4 | 2 | 4 | 2 | 3 | 3.9 | 0.26 |
| jackrabbit-oak | 13 | 10 | 8 | 11 | 7 | 1 | 15.0 | 3.25 |
| logging-log4j2 | 2 | 1 | 1 | 2 | 2 | 0 | 150.3 | 5.01 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.00 |
| wicket | 17 | 12 | 12 | 12 | 12 | 8 | 3.3 | 0.93 |
| **total** | **59** | **49** | **41** | **48** | **42** | **18** | **18.4** | **18.05** |

## Status por ferramenta

- status: ok 49, falha_build 9, timeout 1
- jaguar2: ok 41, sem_saida 9, falha_build 8, timeout 1
- matriz: ok 48, falha_build 8, sem_matriz 3

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2487_f2920c26` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.176 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-2659_019edb16` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.116 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-3475_7651b777` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.175 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_CAMEL-3433_e76d23b0` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-9340_1cab39f6` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.491 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-1985_495a5c3c` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.1 s <<< FAILURE! - in org.apache.flink.streaming.runtime.partitioner.ForwardPartitionerTest
- `bugs-dot-jar_FLINK-2734_8b40bb7a` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.886 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_OAK-1093_d7f0f180` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 30, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 6.618 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_OAK-1096_be44b816` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 33, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 4.071 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_OAK-1216_e403e003` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 71.254 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-531_90c45a02` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.6-SNAPSHOT
- `bugs-dot-jar_OAK-748_503451c1` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-359_296ea4a5` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-128_7e1000dd` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2202_24ac1a35` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2350_cd281092` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2993_0b4f78cc` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-442_246d53c5` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Some problems were encountered while processing the POMs:

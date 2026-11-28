# Lote j2fork_f15 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T00:41:31+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34925 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34925 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-25T02:22:16+00:00
```

Tempo de relógio: 1.68 h; 59 bugs; 35.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 0.8 | 0.03 |
| camel | 7 | 6 | 5 | 6 | 6 | 2 | 42.5 | 4.96 |
| commons-math | 11 | 11 | 11 | 11 | 11 | 8 | 11.9 | 2.18 |
| flink | 4 | 4 | 1 | 4 | 1 | 1 | 5.1 | 0.34 |
| jackrabbit-oak | 11 | 10 | 10 | 10 | 10 | 2 | 8.7 | 1.60 |
| logging-log4j2 | 4 | 2 | 2 | 4 | 4 | 0 | 150.6 | 10.04 |
| maven | 5 | 5 | 5 | 5 | 5 | 4 | 0.7 | 0.06 |
| wicket | 15 | 14 | 14 | 14 | 13 | 11 | 3.7 | 0.92 |
| **total** | **59** | **54** | **48** | **54** | **50** | **28** | **20.5** | **20.12** |

## Status por ferramenta

- status: ok 54, falha_build 3, timeout 2
- jaguar2: ok 48, sem_saida 6, falha_build 3, timeout 2
- matriz: ok 54, falha_build 3, sem_matriz 2

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-2857_9fcca2ed` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.126 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_ACCUMULO-3150_72fd6bec` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 2.44 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterStartStopTest
- `bugs-dot-jar_CAMEL-3314_4badd9c5` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_CAMEL-9641_9a6e6d8a` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 3, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 1.32 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-1922_ccd574a4` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.761 s <<< FAILURE! - in org.apache.flink.runtime.util.DataInputOutputSerializerTest
- `bugs-dot-jar_FLINK-2817_5dfc897b` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.622 s <<< FAILURE! - in org.apache.flink.streaming.util.TypeInformationSerializationSchemaTest
- `bugs-dot-jar_FLINK-3513_d90672fd` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.883 s <<< FAILURE! - in org.apache.flink.streaming.util.HDFSCopyUtilitiesTest
- `bugs-dot-jar_OAK-606_f0fbacab` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] Failed to execute goal on project oak-core: Could not resolve dependencies for project org.apache.jackrabbit:oak-core:bundle:0.7-SNAPSHOT
- `bugs-dot-jar_LOG4J2-310_3f1e0fdc` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_LOG4J2-492_61ccbb95` maven=timeout jaguar2=timeout matriz=ok: 
- `bugs-dot-jar_WICKET-1677_01a3dd66` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

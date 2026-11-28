# Lote j2fork_g05 - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-11-25T23:36:50+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44405 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44405 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-26T01:39:17+00:00
```

Tempo de relógio: 2.04 h; 27 bugs; 13.2 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 2 | 2 | 2 | 0 | 2.9 | 0.20 |
| camel | 3 | 2 | 1 | 2 | 2 | 2 | 48.2 | 2.41 |
| commons-math | 5 | 5 | 5 | 5 | 5 | 4 | 12.0 | 1.00 |
| flink | 2 | 2 | 1 | 2 | 1 | 0 | 5.8 | 0.19 |
| jackrabbit-oak | 4 | 4 | 3 | 4 | 4 | 1 | 25.2 | 1.68 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 5.1 | 0.08 |
| wicket | 8 | 7 | 7 | 7 | 7 | 5 | 3.5 | 0.47 |
| **total** | **27** | **25** | **20** | **23** | **22** | **12** | **13.4** | **6.03** |

## Status por ferramenta

- status: ok 25, falha_build 2
- jaguar2: ok 20, sem_saida 5, falha_build 2
- matriz: ok 23, sem_matriz 2, falha_build 2

## Bugs sem matriz ou com Jaguar 2 não ok

- `bugs-dot-jar_ACCUMULO-1544_0cf2ff72` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 8.965 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterTest
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=ok jaguar2=sem_saida matriz=sem_matriz: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.09 s <<< FAILURE! - in org.apache.accumulo.core.file.rfile.RFileTest
- `bugs-dot-jar_CAMEL-3760_5225e6e3` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-9672_84922699` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 3, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 1.444 s <<< FAILURE! - in org.apache.camel.UnitOfWorkSyncProcessTest
- `bugs-dot-jar_FLINK-2515_06e2da35` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 2, Skipped: 0, Time elapsed: 0.962 s <<< FAILURE! - in org.apache.flink.runtime.akka.FlinkUntypedActorTest
- `bugs-dot-jar_OAK-3872_c13708e3` maven=ok jaguar2=sem_saida matriz=ok: [ERROR] Tests run: 22, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 6.833 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.blob.RDBBlobStoreTest
- `bugs-dot-jar_WICKET-5701_087c0a26` maven=falha_build jaguar2=falha_build matriz=falha_build: [ERROR] COMPILATION ERROR :

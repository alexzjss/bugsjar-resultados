# Lote jaguar_j03 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:12:01+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38455 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38455 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:11:47+00:00
```

Tempo de relógio: 4.00 h; 53 bugs; 13.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 1 | 1 | 1 | 1 | 0 | 1.5 | 0.05 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 54.2 | 5.42 |
| commons-math | 10 | 10 | 10 | 10 | 10 | 7 | 10.8 | 1.81 |
| flink | 6 | 6 | 1 | 6 | 1 | 3 | 7.7 | 0.77 |
| jackrabbit-oak | 9 | 9 | 9 | 9 | 9 | 1 | 7.2 | 1.09 |
| logging-log4j2 | 3 | 1 | 0 | 1 | 0 | 0 | 42.5 | 2.13 |
| maven | 4 | 4 | 4 | 4 | 4 | 3 | 0.7 | 0.05 |
| wicket | 13 | 11 | 11 | 11 | 11 | 6 | 3.0 | 0.66 |
| **total** | **53** | **48** | **42** | **48** | **42** | **22** | **13.5** | **11.96** |

## Status por ferramenta

- status: ok 48, falha_build 3, timeout 2
- jaguar2: ok 42, sem_saida 6, falha_build 3, timeout 2
- jaguar1: ok 48, sem_classes 3, sem_saida_rc1 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2544_7ec60f1b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_FLINK-2460_a17d4e82` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.027 s <<< FAILURE! - in org.apache.flink.runtime.io.network.partition.SpillableSubpartitionTest
- `bugs-dot-jar_FLINK-2968_59685903` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.flink.streaming.api.operators.FoldWindowFunctionTest
- `bugs-dot-jar_FLINK-3189_a5b05566` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.209 s <<< FAILURE! - in org.apache.flink.client.CliFrontendInfoTest
- `bugs-dot-jar_FLINK-3314_8fc7e7af` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 60.066 s <<< FAILURE! - in org.apache.flink.streaming.runtime.tasks.StreamTaskTest
- `bugs-dot-jar_FLINK-3342_8e3e2f8f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.009 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_LOG4J2-101_c79a743b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.011 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.RoutingAppenderTest
- `bugs-dot-jar_LOG4J2-1402_7792679c` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.087 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-378_ef8517e4` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_WICKET-2181_d79d0192` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2882_ebe56869` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

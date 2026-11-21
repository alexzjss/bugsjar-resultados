# Lote jaguar_j02 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:59+00:00
workers=3
nproc=4
Mem:              15           0          13           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42345 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42345 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T02:27:37+00:00
```

Tempo de relógio: 5.26 h; 53 bugs; 10.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 5 | 4 | 2 | 1 | 2 | 26.9 | 3.13 |
| camel | 6 | 6 | 6 | 6 | 6 | 3 | 52.0 | 5.20 |
| commons-math | 10 | 10 | 10 | 10 | 10 | 6 | 8.9 | 1.49 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 2.5 | 0.04 |
| jackrabbit-oak | 13 | 13 | 11 | 13 | 11 | 4 | 14.8 | 3.20 |
| logging-log4j2 | 2 | 1 | 0 | 1 | 0 | 0 | 31.1 | 1.04 |
| wicket | 14 | 12 | 12 | 12 | 12 | 6 | 3.1 | 0.72 |
| **total** | **53** | **48** | **43** | **45** | **40** | **21** | **16.8** | **14.83** |

## Status por ferramenta

- status: ok 48, falha_build 4, timeout 1
- jaguar2: ok 43, sem_saida 5, falha_build 4, timeout 1
- jaguar1: ok 45, sem_classes 4, timeout 3, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-209_397f86f6` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.018 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.user.RegExFilterTest
- `bugs-dot-jar_ACCUMULO-217_add180fb` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2671_17344890` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3006_d6472040` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-4138_eb0f9b41` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.012 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.commands.CompactCommandTest
- `bugs-dot-jar_ACCUMULO-795_9453bcfa` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2800_b654e989` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.009 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.runtime.kryo.KryoClearedBufferTest
- `bugs-dot-jar_OAK-1227_117b0a3d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 63.677 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-2524_977a31d8` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 1, Skipped: 0, Time elapsed: 0.044 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.NodeStateAnalyzerFactoryTest
- `bugs-dot-jar_LOG4J2-102_7f391872` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.036 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.RoutingAppenderTest
- `bugs-dot-jar_LOG4J2-293_25cb587a` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_WICKET-172_99e22ce4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2961_3d8c9d75` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

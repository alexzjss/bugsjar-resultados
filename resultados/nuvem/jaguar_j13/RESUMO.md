# Lote jaguar_j13 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T02:27:31+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45291 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45291 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T03:42:21+00:00
```

Tempo de relógio: 1.25 h; 54 bugs; 43.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 3 | 3 | 0 | 0 | 2 | 26.1 | 3.05 |
| camel | 6 | 6 | 6 | 6 | 6 | 2 | 52.1 | 5.21 |
| commons-math | 7 | 7 | 7 | 7 | 7 | 3 | 9.0 | 1.05 |
| flink | 3 | 3 | 1 | 3 | 1 | 2 | 12.4 | 0.62 |
| jackrabbit-oak | 13 | 10 | 9 | 11 | 9 | 5 | 22.6 | 4.89 |
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 0 | 1.4 | 0.02 |
| maven | 4 | 4 | 4 | 4 | 4 | 3 | 0.5 | 0.03 |
| wicket | 13 | 12 | 12 | 12 | 12 | 6 | 3.9 | 0.84 |
| **total** | **54** | **46** | **42** | **44** | **39** | **23** | **17.5** | **15.71** |

## Status por ferramenta

- status: ok 46, falha_build 5, timeout 3
- jaguar2: ok 42, falha_build 5, sem_saida 4, timeout 3
- jaguar1: ok 44, sem_classes 5, timeout 3, sem_saida_rc1 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1505_b082fc1e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-178_efef09b0` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 4, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.675 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.FamilyIntersectingIteratorTest
- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-189_6dbbdc21` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-218_3d55560a` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2713_6138a80f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3229_891584fb` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_FLINK-1930_4dbf030a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.flink.runtime.io.network.buffer.NetworkBufferPoolTest
- `bugs-dot-jar_FLINK-2964_76bebd42` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.019 s <<< FAILURE! - in org.apache.flink.runtime.util.ZooKeeperUtilTest
- `bugs-dot-jar_OAK-1216_e403e003` maven=timeout jaguar2=timeout jaguar1=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 64.844 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-3013_eabb4066` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/ValueFactory
- `bugs-dot-jar_OAK-3053_7552a10b` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 9, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 1.509 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LuceneIndexEditorTest
- `bugs-dot-jar_OAK-3872_c13708e3` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_LOG4J2-71_2afe3dff` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.035 s <<< FAILURE! - in org.apache.logging.log4j.core.appender.routing.RoutingAppenderTest
- `bugs-dot-jar_WICKET-2065_9da430fb` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

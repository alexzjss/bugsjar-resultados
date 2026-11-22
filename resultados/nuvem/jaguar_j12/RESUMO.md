# Lote jaguar_j12 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-20T21:11:43+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45127 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45127 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:57:02+00:00
```

Tempo de relógio: 4.76 h; 54 bugs; 11.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 2 | 1 | 2 | 1 | 1 | 0.8 | 0.07 |
| camel | 6 | 6 | 6 | 6 | 6 | 3 | 54.5 | 5.45 |
| commons-math | 9 | 9 | 9 | 9 | 9 | 5 | 9.6 | 1.44 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 12.6 | 0.21 |
| jackrabbit-oak | 14 | 13 | 9 | 13 | 9 | 5 | 17.9 | 4.18 |
| logging-log4j2 | 3 | 1 | 0 | 1 | 0 | 0 | 40.3 | 2.02 |
| maven | 6 | 6 | 6 | 6 | 6 | 4 | 0.9 | 0.09 |
| wicket | 10 | 10 | 10 | 10 | 10 | 9 | 4.7 | 0.78 |
| **total** | **54** | **48** | **41** | **48** | **41** | **27** | **15.8** | **14.22** |

## Status por ferramenta

- status: ok 48, falha_build 3, timeout 3
- jaguar2: ok 41, sem_saida 7, falha_build 3, timeout 3
- jaguar1: ok 48, sem_classes 3, sem_saida_rc1 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1730_872b6db3` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-1986_a5e3ed3b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>junit</groupId>
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>br.usp.each.saeg</groupId> should be placed before <groupId>commons-httpclient</groupId>
- `bugs-dot-jar_ACCUMULO-3945_36225565` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.227 s <<< FAILURE! - in org.apache.accumulo.shell.ShellOptionsJCTest
- `bugs-dot-jar_FLINK-1922_ccd574a4` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.023 s <<< FAILURE! - in org.apache.flink.runtime.taskmanager.TaskInputSplitProviderTest
- `bugs-dot-jar_OAK-1225_3535afe2` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 29.854 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest
- `bugs-dot-jar_OAK-1731_024e5d37` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 7, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 5.921 s <<< FAILURE! - in org.apache.jackrabbit.oak.upgrade.RepositoryUpgradeTest
- `bugs-dot-jar_OAK-2235_29d3d8f1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 22, Failures: 1, Errors: 0, Skipped: 1, Time elapsed: 2.114 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.index.lucene.LucenePropertyIndexTest
- `bugs-dot-jar_OAK-3019_5135cf4b` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_OAK-3897_94c6c575` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 2, Skipped: 0, Time elapsed: 0.036 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.DocumentMKResetTest
- `bugs-dot-jar_LOG4J2-139_50e19247` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-293_ca59ece6` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-763_b2ec5106` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.032 s <<< FAILURE! - in org.apache.logging.log4j.message.ObjectMessageTest

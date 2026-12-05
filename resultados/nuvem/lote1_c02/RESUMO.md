# Lote lote1_c02 - resumo

```
inicio=2026-12-04T23:12:57+00:00
workers=3
nproc=4
Mem:              15           0           3           0          12          14
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44753 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44753 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-04T23:49:52+00:00
```

Tempo de relógio: 0.62 h; 32 bugs; 52.0 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 968 | 0.81 |
| jackrabbit-oak | 24 | 20 | 4 | 0 | 0 | 0 | 12 | 150 | 1.00 |
| wicket | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 14 | 0.02 |

## Bugs que não deram ok

- `bugs-dot-jar_ACCUMULO-366_db4a291f` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-412_5594b2e0` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-412_be2fdba7` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-4036_f4324736` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-4300_06c367af` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-4359_002c5845` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-4420_d645112f` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_WICKET-16_6c5083b4` (falha_build): [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2334_96330447` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2993_0b4f78cc` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-428_4a6a573b` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-442_246d53c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_OAK-612_df9e6913`: ausentes ['org.apache.jackrabbit.oak.jcr.OrderableNodesTest.testSimpleOrdering'], extras ['org.apache.jackrabbit.core.query.SQL2OrderByTest.testOrderByScore', 'org.apache.jackrabbit.mk.MicroKernelImplTest.rebaseAddExistingProperties', 'org.apache.jackrabbit.mk.store.DefaultRevisionStoreTest.testRevisionHistory', 'org.apache.jackrabbit.oak.jcr.OrderableNodesTest.testAddNode', 'org.apache.jackrabbit.oak.plugins.index.old.PrefixIndexTest.test']

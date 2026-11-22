# Lote jaguar_w01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T06:02:27+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33099 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33099 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T06:03:19+00:00
```

Tempo de relógio: 0.01 h; 8 bugs; 553.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 3 | 3 | 0 | 0 | 2 | 23.0 | 3.07 |
| **total** | **8** | **3** | **3** | **0** | **0** | **2** | **23.0** | **3.07** |

## Status por ferramenta

- status: falha_build 5, ok 3
- jaguar2: falha_build 5, ok 3
- jaguar1: sem_classes 5, timeout 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-151_b007b22e` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.037 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.CombinerTest
- `bugs-dot-jar_ACCUMULO-1544_0cf2ff72` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-1730_872b6db3` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-1732_941e3cb1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-178_2f0643a9` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-178_efef09b0` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] Tests run: 4, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 0.760 s <<< FAILURE! -- in org.apache.accumulo.core.iterators.FamilyIntersectingIteratorTest
- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-1800_8ec4cb84` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>

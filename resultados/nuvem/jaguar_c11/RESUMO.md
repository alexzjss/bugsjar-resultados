# Lote jaguar_c11 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-04T23:14:49+00:00
workers=3
nproc=4
Mem:              15           0           3           0          12          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38709 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38709 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T01:44:22+00:00
```

Tempo de relógio: 2.49 h; 15 bugs; 6.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 2 | 2 | 2 | 2 | 1 | 3.0 | 0.15 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 12.0 | 0.20 |
| jackrabbit-oak | 5 | 4 | 5 | 5 | 5 | 3 | 6.2 | 0.52 |
| logging-log4j2 | 4 | 3 | 2 | 3 | 2 | 1 | 33.8 | 2.25 |
| wicket | 2 | 1 | 2 | 2 | 2 | 1 | 2.3 | 0.08 |
| **total** | **15** | **11** | **12** | **13** | **12** | **6** | **12.8** | **3.20** |

## Status por ferramenta

- status: ok 11, falha_build 2, timeout 1, sem_testes 1
- jaguar2: ok 12, falha_build 1, timeout 1, sem_saida 1
- jaguar1: ok 13, sem_classes 1, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-795_9453bcfa` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Plugin org.apache.maven.plugins:maven-remote-resources-plugin:1.2.1 or one of its dependencies could not be resolved:
- `bugs-dot-jar_LOG4J2-1402_7792679c` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.095 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest
- `bugs-dot-jar_LOG4J2-410_8f0c4871` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.029 s <<< FAILURE! - in org.apache.logging.slf4j.SerializeTest

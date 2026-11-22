# Lote jaguar_w12 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:01:53+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45477 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45477 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T05:44:31+00:00
```

Tempo de relógio: 1.71 h; 8 bugs; 4.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| jackrabbit-oak | 8 | 7 | 4 | 7 | 4 | 4 | 34.6 | 4.61 |
| **total** | **8** | **7** | **4** | **7** | **4** | **4** | **34.6** | **4.61** |

## Status por ferramenta

- status: ok 7, timeout 1
- jaguar2: ok 4, sem_saida 3, timeout 1
- jaguar1: ok 7, sem_saida_rc1 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_OAK-3324_5f863af6` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: javax/jcr/Credentials
- `bugs-dot-jar_OAK-3510_01f5a26f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.123 s <<< FAILURE! - in org.apache.jackrabbit.oak.spi.security.authentication.external.ExternalIdentityRef
- `bugs-dot-jar_OAK-3872_c13708e3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 22, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 3.024 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.blob.RDBBlobStoreTest
- `bugs-dot-jar_OAK-3897_94c6c575` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 2, Skipped: 0, Time elapsed: 0.077 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.DocumentMKResetTest

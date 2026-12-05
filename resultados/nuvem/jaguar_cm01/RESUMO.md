# Lote jaguar_cm01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-04T23:13:59+00:00
workers=1
nproc=4
Mem:              15           0           3           0          12          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38269 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38269 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T01:32:30+00:00
```

Tempo de relógio: 2.31 h; 3 bugs; 1.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| jackrabbit-oak | 3 | 3 | 0 | 3 | 0 | 0 | 46.2 | 2.31 |
| **total** | **3** | **3** | **0** | **3** | **0** | **0** | **46.2** | **2.31** |

## Status por ferramenta

- status: ok 3
- jaguar2: sem_saida 3
- jaguar1: ok 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_OAK-1081_4ce4e3c9` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 21.706 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.security.privilege.PrivilegeRegistrationTest
- `bugs-dot-jar_OAK-1096_be44b816` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 33, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 3.589 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_OAK-1216_e403e003` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 440, Failures: 0, Errors: 4, Skipped: 12, Time elapsed: 36.019 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.RepositoryTest

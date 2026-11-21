# Lote jaguar_t08 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:37:10+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34675 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=34675 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
```

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 0 | 0 | 1 | 120.6 | 2.01 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 0 | 19.0 | 0.32 |
| logging-log4j2 | 2 | 0 | 0 | 0 | 0 | 0 | 120.3 | 4.01 |
| **total** | **4** | **2** | **2** | **1** | **1** | **1** | **95.0** | **6.34** |

## Status por ferramenta

- status: ok 2, timeout 2
- jaguar2: ok 2, timeout 2
- jaguar1: sem_saida_rc1 2, timeout 1, ok 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-334_9d8cc45d` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_LOG4J2-378_ef8517e4` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-398_2c966ad9` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer

# Lote jaguar_w06 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T14:10:57+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40999 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40999 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T16:09:57+00:00
```

Tempo de relógio: 1.98 h; 8 bugs; 4.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 5 | 5 | 0 | 0 | 2 | 30.9 | 2.58 |
| camel | 3 | 3 | 3 | 3 | 3 | 3 | 52.9 | 2.64 |
| **total** | **8** | **8** | **8** | **3** | **3** | **5** | **39.1** | **5.22** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: sem_saida_rc143 5, ok 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-633_8dad5e0f` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-776_dc9f23d9` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-795_9453bcfa` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-821_a450ac2f` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-907_4aeaeb2a` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.

# Lote jaguar_w04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:11:24+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T04:12:36+00:00
```

Tempo de relógio: 0.02 h; 8 bugs; 400.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 0 | 0 | 0 | 0 | 0 | 0.4 | 0.05 |
| **total** | **8** | **0** | **0** | **0** | **0** | **0** | **0.4** | **0.05** |

## Status por ferramenta

- status: falha_build 8
- jaguar2: falha_build 8
- jaguar1: sem_classes 5, sem_classes,sem_classes,sem_classes 2, sem_classes,sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes,sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-3015_f848178e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-3055_94c2a31f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=falha_build jaguar1=sem_classes,sem_classes,sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <groupId>com.beust</groupId> should be placed before <groupId>org.ow2.asm</groupId>

# Lote jaguar_w19 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:09:38+00:00
workers=2
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39861 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39861 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T04:09:57+00:00
```

Tempo de relógio: 0.01 h; 8 bugs; 1515.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 8 | 2 | 2 | 2 | 2 | 1 | 1.7 | 0.22 |
| **total** | **8** | **2** | **2** | **2** | **2** | **1** | **1.7** | **0.22** |

## Status por ferramenta

- status: falha_build 6, ok 2
- jaguar2: falha_build 6, ok 2
- jaguar1: sem_classes 6, ok 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_WICKET-2181_d79d0192` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2261_089303f4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2337_36a41358` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2368_fae1601b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2882_ebe56869` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-2961_3d8c9d75` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

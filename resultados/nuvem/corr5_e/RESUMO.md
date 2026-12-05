# Lote corr5_e - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-05T14:09:26+00:00
workers=2
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32935 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32935 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T14:23:55+00:00
```

Tempo de relógio: 0.24 h; 17 bugs; 70.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 0 | 1.2 | 0.02 |
| flink | 1 | 1 | 1 | 1 | 1 | 1 | 2.0 | 0.03 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 0 | 3.8 | 0.19 |
| wicket | 12 | 7 | 7 | 7 | 7 | 5 | 0.8 | 0.16 |
| **total** | **17** | **12** | **12** | **12** | **12** | **6** | **1.4** | **0.41** |

## Status por ferramenta

- status: ok 12, falha_build 5
- jaguar2: ok 12, falha_build 5
- jaguar1: ok 12, sem_classes 5

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_WICKET-128_7e1000dd` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-16_3431e60d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-172_99e22ce4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] [ERROR] Could not find the selected project in the reactor: wicket @
- `bugs-dot-jar_WICKET-2882_ebe56869` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-2961_3d8c9d75` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

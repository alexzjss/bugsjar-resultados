# Lote jaguar_r04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:25:39+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38433 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38433 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T00:27:21+00:00
```

Tempo de relógio: 0.03 h; 7 bugs; 247.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 0 | 0 | 0 | 0 | 0 | 0.7 | 0.08 |
| **total** | **7** | **0** | **0** | **0** | **0** | **0** | **0.7** | **0.08** |

## Status por ferramenta

- status: falha_build 7
- jaguar2: falha_build 7
- jaguar1: sem_classes 7

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1199_813109d7` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <build> should be placed before <profiles>
- `bugs-dot-jar_ACCUMULO-1514_fb25913c` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-1800_8ec4cb84` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <build> should be placed before <profiles>
- `bugs-dot-jar_ACCUMULO-2544_7ec60f1b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-2742_1f7dd2d5` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-3408_81d25bc2` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>

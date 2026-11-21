# Lote jaguar_r03 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:27:13+00:00
workers=3
nproc=4
Mem:              15           0          13           0           1          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43725 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43725 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T00:28:59+00:00
```

Tempo de relógio: 0.03 h; 7 bugs; 237.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 1 | 0 | 1 | 0 | 1 | 0.7 | 0.08 |
| **total** | **7** | **1** | **0** | **1** | **0** | **1** | **0.7** | **0.08** |

## Status por ferramenta

- status: falha_build 6, ok 1
- jaguar2: falha_build 6, sem_saida 1
- jaguar1: sem_classes 6, ok 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2671_17344890` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-2748_ff8c2383` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-2962_023be574` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 0.041 s <<< FAILURE! - in org.apache.accumulo.server.fs.VolumeManagerImplTest
- `bugs-dot-jar_ACCUMULO-3424_27d4ee21` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-3634_9339ecf8` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>
- `bugs-dot-jar_ACCUMULO-4029_5ca779a0` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <configuration> should be placed before <executions>

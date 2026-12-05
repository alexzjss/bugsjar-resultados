# Lote corr5_b - resumo

```
inicio=2026-12-05T13:08:25+00:00
workers=2
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38411 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38411 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T13:12:00+00:00
```

Tempo de relógio: 0.06 h; 10 bugs; 167.4 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 10 | 2 | 8 | 0 | 0 | 0 | 1 | 28 | 0.08 |

## Bugs que não deram ok

- `bugs-dot-jar_WICKET-2334_96330447` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-294_5c592d85` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-2993_0b4f78cc` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-3065_b293b75c` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-428_4a6a573b` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-428_d906576c` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-442_246d53c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-5701_087c0a26` (falha_build): [ERROR] COMPILATION ERROR :

## Bugs ok com falhas diferentes da referência


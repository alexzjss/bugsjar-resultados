# Lote jaguar_r01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:38:42+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38085 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38085 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T00:46:25+00:00
```

Tempo de relógio: 0.13 h; 7 bugs; 54.4 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 6 | 2 | 6 | 2 | 2 | 3.0 | 0.35 |
| **total** | **7** | **6** | **2** | **6** | **2** | **2** | **3.0** | **0.35** |

## Status por ferramenta

- status: ok 6, falha_build 1
- jaguar2: sem_saida 4, ok 2, falha_build 1
- jaguar1: ok 6, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2487_f2920c26` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 20, Failures: 3, Errors: 2, Skipped: 0, Time elapsed: 0.034 s <<< FAILURE! - in org.apache.accumulo.core.data.ValueTest
- `bugs-dot-jar_ACCUMULO-2659_019edb16` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.accumulo.core.util.format.ShardedTableDistributionFormatterTest
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.014 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.InputTableConfigTest
- `bugs-dot-jar_ACCUMULO-3218_1b35d263` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 9, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.062 s <<< FAILURE! - in org.apache.accumulo.core.client.ZooKeeperInstanceTest
- `bugs-dot-jar_ACCUMULO-3474_cfb832a1` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <build> should be placed before <profiles>

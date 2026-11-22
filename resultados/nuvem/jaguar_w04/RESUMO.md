# Lote jaguar_w04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:13:18+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T04:20:26+00:00
```

Tempo de relógio: 0.12 h; 8 bugs; 67.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 7 | 0 | 8 | 0 | 3 | 2.0 | 0.26 |
| **total** | **8** | **7** | **0** | **8** | **0** | **3** | **2.0** | **0.26** |

## Status por ferramenta

- status: ok 7, falha_build 1
- jaguar2: sem_saida 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.053 s <<< FAILURE! - in org.apache.accumulo.server.master.balancer.DefaultLoadBalancerTest
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.007 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.accumulo.server.fs.VolumeManagerImplTest
- `bugs-dot-jar_ACCUMULO-3015_f848178e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.022 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_ACCUMULO-3055_94c2a31f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 7.457 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterStartStopTest
- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.002 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.InputTableConfigTest

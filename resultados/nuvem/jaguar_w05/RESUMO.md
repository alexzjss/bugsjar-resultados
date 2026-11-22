# Lote jaguar_w05 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T14:11:42+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38195 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38195 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T14:44:21+00:00
```

Tempo de relógio: 0.54 h; 8 bugs; 14.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 8 | 5 | 5 | 2 | 2 | 12.2 | 1.63 |
| **total** | **8** | **8** | **5** | **5** | **2** | **2** | **12.2** | **1.63** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 5, sem_saida 3
- jaguar1: ok 5, sem_saida_rc143 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-334_9d8cc45d` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-3383_97f16db4` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 1.049 s <<< FAILURE! - in org.apache.accumulo.start.classloader.vfs.AccumuloVFSClassLoaderTest
- `bugs-dot-jar_ACCUMULO-3475_7651b777` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.078 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.command.FormatterCommandTest
- `bugs-dot-jar_ACCUMULO-3897_699b8bf0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.772 s <<< FAILURE! - in org.apache.accumulo.master.tableOps.ShutdownTServerTest
- `bugs-dot-jar_ACCUMULO-414_116d5928` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-414_ebf22df0` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.

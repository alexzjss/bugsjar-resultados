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

## Notas da execução (intervenção manual)

- **Jaguar 1 travado em 3 bugs (ACCUMULO-334, 414_116d5928, 414_ebf22df0):** o log do Jaguar 1 parou logo depois
  da análise (14:12:44) com um `NullPointerException` na thread `AccumuloFilesystemAlterationMonitor` (thread não
  daemon do Accumulo), e a JVM ficou ociosa (~1% CPU) por mais de 25 min, sem gravar `control-flow-1.xml`. Parei
  as três JVMs manualmente (`kill`) às ~14:43 em vez de esperar o timeout de 3600 s. Por isso o status ficou
  `sem_saida_rc143` (código 143 = SIGTERM), e não `timeout`. Os logs (`jaguar1_1.log.gz`) estão completos.
  Causa provável: o JVM não encerra quando a thread do monitor do Accumulo fica viva; não tentei corrigir.
- **Jaguar 2 `sem_saida` em 3 bugs (ACCUMULO-3383, 3475, 3897):** o `jaguar2.xml` foi gerado, mas o
  `jaguar2.csv` ficou vazio (0 bytes); `injecao.err` também vazio. Afeta os três que já rodaram com Jaguar 1 `ok`
  e com o Maven `ok`, mas não tem a causa confirmada. Não fiz ajuste local (não houve tentativa de correção).
- **Ajustes locais:** nenhum. Não alterei o injetor, o pom de teste nem a `main`.
- **Mensagens de `cp` em `/tmp/jaguar_tools`:** corridas entre os workers ao copiar as ferramentas; os arquivos
  já existiam e o marcador `ok` estava presente, então não afetou os resultados.
- **Ambiente:** `preparar_jaguar.sh` rodou sem erros (JDK 8, javac 7, Maven 3.8.8, usuário `builder`).

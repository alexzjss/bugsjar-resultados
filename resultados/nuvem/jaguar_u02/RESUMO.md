# Lote jaguar_u02 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T13:58:37+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40743 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40743 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T14:11:57+00:00
```

Tempo de relógio: 0.22 h; 9 bugs; 40.5 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 0 | 3 | 0 | 0 | 2.8 | 0.14 |
| flink | 3 | 3 | 1 | 3 | 1 | 2 | 9.8 | 0.49 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 1 | 9.1 | 0.15 |
| logging-log4j2 | 2 | 2 | 2 | 2 | 2 | 0 | 2.2 | 0.07 |
| **total** | **9** | **9** | **4** | **9** | **4** | **3** | **5.7** | **0.86** |

## Status por ferramenta

- status: ok 9
- jaguar2: sem_saida 5, ok 4
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1800_3143b9c5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 25.4 s <<< FAILURE! - in org.apache.accumulo.proxy.SimpleTest
- `bugs-dot-jar_ACCUMULO-2742_1f7dd2d5` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.016 s <<< FAILURE! - in org.apache.accumulo.core.util.format.ShardedTableDistributionFormatterTest
- `bugs-dot-jar_ACCUMULO-3897_699b8bf0` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.53 s <<< FAILURE! - in org.apache.accumulo.master.tableOps.ShutdownTServerTest
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.023 s <<< FAILURE! - in org.apache.flink.runtime.instance.InstanceConnectionInfoTest
- `bugs-dot-jar_FLINK-2484_d738430c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 10, Errors: 0, Skipped: 0, Time elapsed: 0.035 s <<< FAILURE! - in org.apache.flink.streaming.runtime.io.BarrierBufferTest

## Diagnóstico do sem_saida (frente u02)

Causa observada: o CSV do Jaguar 2 (`CsvExporter.write`) só grava linhas com Ochiai > 0. Sem teste falhando (flag
do listener) que cubra linhas das classes do módulo, o `jaguar2.csv` e o `jaguar2.xml` ficam com 0 bytes, mesmo
com `jacoco.exec` gravado e testes falhando no Surefire. Reproduzido com JUnit mínimo: sem falhas, CSV vazio; com uma
falha que cobre a classe, CSV com linhas.

Não reproduzido: o caso LOG4J2-101 (sem_saida no jaguar-j03) rodou com ok nesta frente. A hipótese de cobertura de
classes fora do módulo (-pl -am) não foi testada nos bugs restantes.

Correção geral: nenhuma aplicada. O injetor da main não foi alterado.

## Tentativas

- 1ª rodada: 9 bugs. Cinco com `sem_saida` no Jaguar 2 (FLINK-2484, ACCUMULO-1800, ACCUMULO-2742, ACCUMULO-3897,
  FLINK-1705). Primeira tentativa guardada em `_tentativa1/`.
- Retentativa (1×): os cinco deram `sem_saida` de novo. Os resultados finais são os da retentativa.

## Contagem final (maven / jaguar2 / jaguar1)

- ok / ok / ok: 4 (LOG4J2-101, LOG4J2-94, OAK-3137, FLINK-3534)
- ok / sem_saida / ok: 5 (FLINK-2484, ACCUMULO-1800, ACCUMULO-2742, ACCUMULO-3897, FLINK-1705)

Causa por bug (jaguar2 sem_saida): teste falhando sem cobertura nas classes do módulo, ou listener sem falha
registrada. Não investigado por bug.

## Incidentes de execução

O container reiniciou várias vezes durante a frente (matando o lote sem gravar `fim=`). Após cada reinício, os
`.claim` órfãos foram removidos e o lote relançado (é retomável).

# Lote jaguar_u18 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:43:18+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40413 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40413 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:09:10+00:00
```

Tempo de relógio: 0.43 h; 8 bugs; 18.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 4 | 4 | 3 | 4 | 3 | 2 | 11.1 | 0.74 |
| jackrabbit-oak | 2 | 2 | 1 | 2 | 1 | 1 | 11.3 | 0.38 |
| logging-log4j2 | 2 | 2 | 1 | 2 | 1 | 0 | 2.7 | 0.09 |
| **total** | **8** | **8** | **5** | **8** | **5** | **3** | **9.1** | **1.21** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 5, sem_saida 3
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-2082_0cfa43d7` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.088 s <<< FAILURE! - in org.apache.flink.streaming.api.ChainedRuntimeContextTest
- `bugs-dot-jar_OAK-1081_4ce4e3c9` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 13, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 30.834 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.security.privilege.PrivilegeRegistrationTest
- `bugs-dot-jar_LOG4J2-1061_86d8944f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.013 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest

## Diagnóstico do sem_saida (jaguar2) - frente jaguar_u18

Bugs afetados: LOG4J2-1061 (log4j-slf4j-impl), FLINK-2082 (flink-streaming-core), OAK-1081 (oak-jcr).
Os três passaram pelo Maven com o Jaguar 2 injetado e pela repetição com Surefire 2.22.2 forçado (tentativa 4 de
`tentativas.txt`); o listener não gravou `jaguar2.csv` em nenhuma das duas. O Jaguar 1 deu ok nos três.

Evidências:
- `injecao.jsonl` mostra a injeção aplicada (argLine com o agente JaCoCo, `listener=JaguarJUnitRunListener`, forkCount/reuseForks
  do projeto preservados). `injecao.err` vazio, `mensagens_maven.txt` vazio (nenhuma linha do Jaguar no `maven.log`).
- LOG4J2-1061 é o único com `jaguar2.xml` (1 teste, `pass=1`) e `jaguar2.csv` vazio: a última execução gravou por cima.
- Os 5 bugs com jaguar2 ok (FLINK-2460, FLINK-2964, FLINK-2754, LOG4J2-177, OAK-2559) têm `jaguar2.csv` com centenas de linhas.

Hipóteses testadas nos dados (não confirmadas por execução):
- Várias execuções do Surefire no módulo (default-test/default-tests/test-optional) sobrescrevendo `target/jaguar2.*`:
  descartada para FLINK-2082 e OAK-1081, que têm uma única execução e mesmo assim não gravaram.
- `forkCount` > 1 (1.5C/2C): descartada, porque FLINK-2460 também tem 1.5C e grava normalmente.
- Falha de teste (NPE, erro) no módulo: descartada, porque FLINK-2460 e FLINK-2754 têm falhas e gravam.

Causa: NÃO identificada. O que se sabe é que o listener roda (há `jaguar2.xml` em LOG4J2-1061) mas a exportação
do CSV não sai nos três casos. Próximo passo para fechar: rodar FLINK-2082 com o `JaguarJUnitRunListener` em modo
debug (stderr do `Jaguar.testRunFinished`), que o injetor atual não captura.

Correção: nenhuma aplicada nesta frente. Não há correção testada; o injetor de origin/main não foi alterado.
Nenhuma nova tentativa foi feita, pois sem mudança nova o resultado tende a se repetir.

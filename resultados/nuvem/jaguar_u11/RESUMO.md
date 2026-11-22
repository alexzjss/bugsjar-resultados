# Lote jaguar_u11 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:08:24+00:00
workers=3
nproc=4
Mem:              15           0          12           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42321 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42321 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:10:10+00:00
```

Tempo de relógio: 0.03 h; 8 bugs; 271.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 3 | 3 | 1 | 3 | 1 | 0 | 12.2 | 0.61 |
| jackrabbit-oak | 3 | 3 | 2 | 3 | 2 | 1 | 6.8 | 0.34 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 2.0 | 0.03 |
| wicket | 1 | 1 | 0 | 1 | 0 | 1 | 1.8 | 0.03 |
| **total** | **8** | **8** | **4** | **8** | **4** | **2** | **7.6** | **1.01** |

## Status por ferramenta

- status: ok 8
- jaguar2: sem_saida 4, ok 4
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-1922_ccd574a4` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.047 s <<< FAILURE! - in org.apache.flink.runtime.taskmanager.TaskInputSplitProviderTest
- `bugs-dot-jar_FLINK-2802_88a97768` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.699 s <<< FAILURE! - in org.apache.flink.streaming.api.streamtask.StreamIterationHeadTest
- `bugs-dot-jar_OAK-1096_be44b816` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 33, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 6.168 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest
- `bugs-dot-jar_WICKET-1619_b154d12f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.423 s <<< FAILURE! - in org.apache.wicket.util.license.ApacheLicenceHeaderTest

## Diagnóstico do sem_saida (Jaguar 2) e correção

A coluna de causa acima pega a primeira linha de erro de teste; para o `sem_saida` a causa está abaixo.

**Causas encontradas (4 bugs com `jaguar2=sem_saida`):**

- **FLINK-2802, FLINK-1922 (Scala no flink):** o agente JaCoCo 0.8.7 do Jaguar 2 lança `IOException: Error while analyzing ...class` em `testRunFinished` ao analisar classes geradas pelo Scala (`FieldAccessor$ArrayFieldAccessor.class`, `AkkaUtils$$anonfun$retry$1.class`). O listener morre e não grava `jaguar2.csv`. Acontece nas duas tentativas (Surefire do projeto e Surefire 2.22.2 forçado). Não corrigido: a causa é a análise de classes Scala, não o Surefire.
- **OAK-1096 (jackrabbit-oak):** `OutOfMemoryError` (heap e GC overhead) dentro da JVM de testes: 1330 testes, 44 erros de OOM, num fork único com o agente JaCoCo. O listener não grava o CSV. Não corrigido: aumentar o `-Xmx` mudaria o ambiente do bug.
- **WICKET-1619:** a primeira rodada deu `falha_build` (Maven) por causa do injetor. O projeto declara JUnit 3.8.1 com escopo `compile`, porque o `src/main` usa `junit.framework`. O injetor trocava por JUnit 4.12 com escopo `test`, e o 4.12 não tem `junit.framework`: o main não compilava.

**Correção aplicada e testada (branch `jaguar-u11`, commit `8d2266dc9`):** em `ferramentas/nuvem/injetar_jaguar2.py`, quando o JUnit efetivo é `< 4` e de escopo `compile`/`provided`, o injetor mantém o JUnit do projeto em vez de trocar por 4.12. Testado no WICKET-1619 (repo de teste, depois refeito no lote): Maven `ok`, Jaguar 1 `ok`. O Jaguar 2 continua sem saída, porque o provider JUnit 3 do Surefire ignora o listener. Essa é uma limitação registrada, não resolvida.

**Os outros 4 bugs com `jaguar2` ok** (OAK-1516, LOG4J2-102, OAK-3879, FLINK-3256) não tiveram problema de injeção. O injetor de `origin/main` não foi alterado.

**Observação:** o WICKET-1619 foi refeito no mesmo lote. A linha antiga (`falha_build`) foi removida do `resultados.csv` e a pasta antiga, apagada; o registro atual é o da rodada nova. O OAK-1516 foi rodado antes, como diagnóstico, com o mesmo script e o mesmo lote.

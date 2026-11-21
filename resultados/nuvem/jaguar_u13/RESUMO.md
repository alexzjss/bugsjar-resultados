# Lote jaguar_u13 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:58:29+00:00
workers=3
nproc=4
Mem:              15           0          12           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42771 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=42771 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:09:44+00:00
```

Tempo de relógio: 0.19 h; 8 bugs; 42.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 3 | 3 | 3 | 0 | 1.6 | 0.08 |
| flink | 3 | 3 | 2 | 3 | 2 | 2 | 5.6 | 0.28 |
| logging-log4j2 | 2 | 2 | 0 | 2 | 0 | 0 | 1.1 | 0.04 |
| **total** | **8** | **8** | **5** | **8** | **5** | **2** | **3.0** | **0.39** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 5, sem_saida 3
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-1496_0a4c7694` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.494 s <<< FAILURE! - in org.apache.flink.runtime.io.network.api.reader.BufferReaderTest
- `bugs-dot-jar_LOG4J2-1058_c8fd3c53` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.019 s <<< FAILURE! - in org.apache.logging.slf4j.MarkerTest
- `bugs-dot-jar_LOG4J2-793_73400bfb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 12, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.695 s <<< FAILURE! - in org.apache.logging.slf4j.LoggerTest

## Diagnóstico do sem_saida (branch `jaguar-u13`)

Sintoma: os testes rodavam (Surefire com relatórios) e `target/jaguar2.csv` saía vazio ou nem era gravado.

Causas encontradas (ordem: a primeira delas explica quase todo o caso):

1. **ASM antigo no classpath de teste (corrigido).** A JVM do Surefire morria no fim com
   `class org.jacoco.core.internal.flow.ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class`
   (asm 3.1, `asm:asm`, transitivo; ClassVisitor é interface nele) ou com
   `IllegalArgumentException` em `ClassVisitor.<init>` (asm-all 5.0.4, `org.ow2.asm:asm-all`, do flink). O listener
   do Jaguar 2 (JaCoCo 0.8.7 + ASM 9.1) não roda, e o CSV não é gravado. Casos: ACCUMULO-3006 (teste inicial),
   FLINK-3052, FLINK-3740.
   **Correção** (`ferramentas/nuvem/injetar_jaguar2.py`, commits `cf19e2a4`, `3dac9cbb8`):
   - `org.ow2.asm:{asm,asm-commons,asm-tree,asm-analysis}` 9.1 como dependências diretas de teste (ou troca a versão se o
     projeto já declara);
   - `classpathDependencyExcludes` com `asm:asm` e `org.ow2.asm:asm-all` na configuração do Surefire (o projeto e o
     plugin efetivo continuam iguais; só o classpath de teste perde o ASM antigo).
   Testado: ACCUMULO-3006 (ok/ok/ok, depois de ok/sem_saida antes), FLINK-3052 e FLINK-3740 (sem_saida → ok/ok/ok).

2. **Pom efetivo de multi-módulo não era lido (corrigido).** Com `-pl a,b` o `help:effective-pom` grava `<projects>` sem
   namespace, o injetor não achava o módulo e não copiava a configuração do Surefire (`pom_efetivo: false`).
   Corrigido no mesmo commit `3dac9cbb8`. Afetou LOG4J2-793 (dois módulos).

3. **CSV vazio mesmo com o listener rodando (não corrigido; 3 bugs).** O listener grava `target/jaguar2.csv` a cada
   JVM do Surefire, com `FileWriter` (sobrescreve), e o `jaguar2.xml` sai com os pacotes. Três casos:
   - **LOG4J2-1058**: 3 execuções do Surefire no `log4j-slf4j-impl` (`default-test`, `default-tests`, `test-optional`).
     A falha (`MarkerTest`) está na JVM `default-tests`, mas a última JVM (`test-optional`, 1 teste que passa) sobrescreve
     o CSV com zero linhas. Mitigação possível (não feita): uma execução do Surefire por JVM com CSV em pasta própria.
   - **LOG4J2-793**: nos dois módulos, a última JVM não tem teste falhando (`log4j-to-slf4j`: 11 passam; `log4j-slf4j-impl`:
     o último execução passa). O XML sai (`fail=0`), o CSV sai vazio. Pelo que se vê, é o esperado para quem não tem falha
     para ranquear; a falha `LoggerTest` do Maven não aparece na última JVM.
   - **FLINK-1496**: o XML sai com `fail=1` (`BufferReaderTest.testBackwardsEventWithUninitializedChannel`) e o CSV sai
     vazio, sem erro no Maven. Causa não determinada: o CSV exporter não escreveu linha nenhuma. Não cheguei a ver o motivo
     (o JaCoCo analisou as classes; o erro só aparece como ausência de linhas).

Limite de tentativas: cada bug teve no máximo 2 rodadas. Os três `sem_saida` ficam como estão, e o `jaguar2.xml`
(com o que o listener gravou) continua no repositório.

Outros pontos vistos (não são sem_saida):
- ACCUMULO-3006: `VolumeManagerImplTest.noViewFS` falha com `IOException` (esperava `IllegalArgumentException`): o
  Maven aqui roda como `builder` e sob JaCoCo; a comparação com o Maven puro é feita depois.
- LOG4J2-793 e LOG4J2-1058: o Maven teve `Errors: 1` no `LoggerTest`/`MarkerTest` (NullPointer e ClassCastException
  nas classes do próprio módulo); o Maven 'ok' vem do `testFailureIgnore`.

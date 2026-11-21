# Lote jaguar_u17 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:01:11+00:00
workers=3
nproc=4
Mem:              15           0          11           0           4          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39863 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39863 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:08:56+00:00
```

Tempo de relógio: 0.13 h; 8 bugs; 61.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 1 | 2 | 1 | 0 | 2.1 | 0.07 |
| flink | 1 | 1 | 0 | 1 | 0 | 0 | 7.7 | 0.13 |
| jackrabbit-oak | 4 | 4 | 4 | 4 | 4 | 2 | 6.0 | 0.40 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 3.0 | 0.05 |
| **total** | **8** | **8** | **6** | **8** | **6** | **2** | **4.9** | **0.65** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 6, sem_saida 2
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1544_0cf2ff72` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 7.805 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterTest
- `bugs-dot-jar_FLINK-3314_8fc7e7af` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 60.049 s <<< FAILURE! - in org.apache.flink.streaming.runtime.tasks.StreamTaskTest

## Diagnóstico do jaguar2=sem_saida e correção (branch jaguar-u17)

Lista: 8 bugs que deram `sem_saida` na rodada anterior. Resultado final: maven 8/8 ok, jaguar1 8/8 ok, jaguar2 6/8 ok.

**Causa 1 (corrigida): ASM 3.x no classpath de teste.** O projeto traz `asm:asm` 3.1 transitivo antes do ASM 9 no
classpath do Surefire. O JaCoCo que o listener do Jaguar 2 usa precisa do ASM 5+ (ali `ClassVisitor` é interface), e
falha com `IncompatibleClassChangeError` em `testRunFinished`. O listener aborta e nenhum `jaguar2.csv`/`xml` é gravado.
Evidência: `surefire-reports.tar.gz` do bug (dump com o erro); `maven.log.gz` sem erro, pois o erro ficou no dump do Surefire.
- Correção: passo 5 em `rodar_bug_jaguar.sh`, condicional. Só roda quando o `IncompatibleClassChangeError` aparece nos
  relatórios do Surefire e o jaguar2 não saiu. Repete o Maven com `asm:asm` excluído do classpath de teste
  (`classpathDependencyExcludes` do Surefire, via `injetar_jaguar2.py --asm`). Não altera nenhum bug sem esse erro.
- Tentativas que testei e descartei: (a) pôr `org.ow2.asm:asm:9.1` como primeira dependência direta: quebra o sortpom
  do projeto (`should be placed before`); (b) `-Dsortpom.skip=true`: o goal `verify` não respeita essa propriedade.
- Resultado: ACCUMULO-1986 ficou `ok` nos três Jaguars na 2ª tentativa com a correção. ACCUMULO-1544 perdeu o erro, mas o csv continuou vazio.

**Causa 2 (não resolvida): csv vazio sem exceção.** ACCUMULO-1544 e FLINK-3314 têm `jacoco.exec` gravado, o listener
roda até o fim e o `jaguar2.csv` sai vazio (0 bytes); FLINK-3314 não tem nenhum erro de classe. No ACCUMULO-1544
o `jaguar2.xml` lista os arquivos-fonte sem linhas cobertas. Não consegui identificar a causa neste lote. Fica para a
próxima rodada: ver se o agente grava dados de cobertura nessas JVMs e se os testes do módulo passam pela classe
analisada (`jaguar2.classesDirs`).

**Bugs sem ok:**
- ACCUMULO-1544: jaguar2 `sem_saida` (causa 2). Duas tentativas: a 2ª com a correção de ASM; o erro sumiu, mas o csv continuou vazio.
- FLINK-3314: jaguar2 `sem_saida` (causa 2). Duas tentativas, mesmo resultado.

Nota: esta lista contém bugs que também estão nas frentes `jaguar_j03`, `j06`, `j07`, `j10`, `j13`, `j15`, `j17` e `j20`, mais no lote1.

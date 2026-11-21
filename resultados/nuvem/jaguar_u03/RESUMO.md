# Lote jaguar_u03 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:24:45+00:00
workers=3
nproc=4
Mem:              15           0          11           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:30:42+00:00
```

Tempo de relógio: 0.10 h; 9 bugs; 90.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 4 | 4 | 4 | 1 | 3.5 | 0.23 |
| flink | 1 | 1 | 1 | 1 | 1 | 0 | 20.4 | 0.34 |
| jackrabbit-oak | 1 | 1 | 0 | 1 | 0 | 0 | 0.9 | 0.02 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 0 | 5.6 | 0.28 |
| **total** | **9** | **9** | **8** | **9** | **8** | **1** | **5.8** | **0.87** |

## Status por ferramenta

- status: ok 9
- jaguar2: ok 8, sem_saida 1
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_OAK-3510_01f5a26f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.127 s <<< FAILURE! - in org.apache.jackrabbit.oak.spi.security.authentication.external.ExternalIdentityRef

---

## Diagnóstico do sem_saida (frente u03) e correções aplicadas

Causa geral: no classpath de teste dos projetos antigos entram versões antigas do ASM (`asm:asm` 3.1 e
`org.ow2.asm:asm` 5.0.3, transitivas). O JaCoCo 0.8.7 do Jaguar 2 precisa do ASM 9. Com a versão antiga na frente, a
análise das classes falha e o listener não grava o `jaguar2.csv`:

- `ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class` (ACCUMULO-2544, ACCUMULO-2659): a JVM
  do fork morre com `SurefireBooterForkException`.
- `Error while analyzing .../ReflectionUtil.class` (LOG4J2-1153, LOG4J2-1099): o `IOException` do JaCoCo esconde a causa;
  reproduzido com o ASM 5.0.3 ainda na frente no classpath.

Correções em `ferramentas/nuvem/injetar_jaguar2.py` (só nesta branch):
1. `classpathDependencyExcludes` com `asm:asm` na configuração do Surefire injetada (commit `77eef83be`).
2. `dependencyManagement` fixando `org.ow2.asm:{asm,asm-commons,asm-tree,asm-analysis}` em 9.1, que vale também para o
   transitivo (commit `99c52e43b`).

Tentativas (máximo 2 por bug, contando a rodada original do lote):

| bug | 1ª tentativa (sem correção) | correção testada | 2ª tentativa | situação final |
|---|---|---|---|---|
| ACCUMULO-2544 | sem_saida (fork ClassProbesVisitor) | exclusão asm:asm | ok | ok/ok/ok |
| ACCUMULO-2659 | sem_saida (fork ClassProbesVisitor) | exclusão asm:asm | ok | ok/ok/ok |
| LOG4J2-1153 | sem_saida (Error while analyzing) | exclusão asm:asm (não bastou) | ok (ASM 9.1 fixado) | ok/ok/ok |
| LOG4J2-1099 | sem_saida (Error while analyzing) | exclusão asm:asm (não bastou) | ok (ASM 9.1 fixado) | ok/ok/ok |
| LOG4J2-219 | — (rodou direto, diagnóstico) | — | — | ok/ok/ok |
| ACCUMULO-3229, ACCUMULO-3218, FLINK-3260 | — | — | — | ok/ok/ok |
| OAK-3510 | sem_saida (não é fork) | exclusão asm:asm | sem_saida | sem_saida |

Descartado para o OAK-3510: não há erro de fork nem de ASM. Os testes rodam (17 testes, 1 falha de
`ExternalIdentityRefTest.testGetProviderName`), o `jacoco.exec` tem 109 KB, mas o `jaguar2.csv` tem uma única linha de
dados (sem cabeçalho) e o `jaguar2.xml` não traz classes. Ou seja, o exportador grava quase nada apesar da cobertura.
A causa não foi identificada dentro do limite de tentativas. Próximo passo: rodar o módulo `oak-auth-external` à mão
e comparar a lista de classes do `jacoco.exec` com as de `target/classes` do listener.

Tentativas anteriores retiradas da pasta (guardadas fora do repositório, para conferência): LOG4J2-1153 v1, LOG4J2-1099
v1, OAK-3510 v1, ACCUMULO-2544 e ACCUMULO-2659 com sem_saida.

Contagem final (`resultados.csv`, 9 bugs): status_maven ok 9; jaguar2 ok 8, sem_saida 1; jaguar1 ok 9.

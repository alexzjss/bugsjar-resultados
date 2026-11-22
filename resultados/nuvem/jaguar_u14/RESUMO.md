# Lote jaguar_u14 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:45:02+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37473 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37473 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T11:59:18+00:00
```

Tempo de relógio: 0.24 h; 8 bugs; 33.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 4 | 4 | 3 | 4 | 3 | 2 | 2.2 | 0.14 |
| flink | 2 | 2 | 1 | 2 | 1 | 1 | 7.3 | 0.24 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 0 | 1.1 | 0.02 |
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 0 | 0.5 | 0.01 |
| **total** | **8** | **8** | **5** | **8** | **5** | **3** | **3.1** | **0.41** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 5, sem_saida 3
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 0.011 s <<< FAILURE! - in org.apache.accumulo.server.fs.VolumeManagerImplTest
- `bugs-dot-jar_FLINK-2874_17e7b423` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.027 s <<< FAILURE! - in org.apache.flink.api.java.typeutils.PojoTypeInfoTest
- `bugs-dot-jar_LOG4J2-410_8f0c4871` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.021 s <<< FAILURE! - in org.apache.logging.slf4j.SerializeTest

## Diagnóstico do `jaguar2=sem_saida` e correções (frente jaguar_u14)

Causas encontradas nos logs (`jaguar2/mensagens_maven.txt`, `surefire-reports.tar.gz`, `maven.log.gz`):

1. **ASM antigo no classpath de teste** (causa de 1661, 2928, 2974, e da rodada j02 do ACCUMULO-4138). O JaCoCo 0.8.7
   do Jaguar 2 precisa do ASM 9.1; o projeto traz `asm:asm` 3.1 (groupId antigo) e/ou ASM 6.2 transitivo, que vence no
   classpath. Resultado: `IncompatibleClassChangeError: ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor`
   no `JaCoCoController.analyze`, e o listener não grava o CSV.
   **Correção (injetar_jaguar2.py):** fixa `org.ow2.asm` 9.1 (asm, asm-commons, asm-tree) em escopo de teste; troca
   `asm:asm` direto por `org.ow2.asm:asm` 9.1; exclui `asm:asm` de todas as dependências diretas do módulo.
   **Resultado:** ACCUMULO-1661 passou a `jaguar2=ok` (2ª tentativa); ACCUMULO-2928 também `ok` (1ª retentativa).
2. **Pom efetivo de `-pl` com vários módulos** (ACCUMULO-2974). O `help:effective-pom` grava um `<projects>` com um
   `<project>` por módulo, com namespace; o injetor só lia um `<project>` raiz e não achava o módulo
   (`projeto accumulo-server-base não encontrado no pom efetivo`). Sem isso, o Surefire do projeto não era copiado.
   **Correção:** o injetor remove os namespaces e escolhe o `<project>` pelo nome local. Testado: ACCUMULO-1661 leu
   o Surefire 2.12.4 corretamente.
3. **Exceção do JaCoCo em uma classe** (FLINK-2874, sem_saida, não resolvido): `IOException: Error while analyzing
   .../LocalEnvironment$ShutdownThread.class` no `JaCoCoController.analyze`. Uma classe que o JaCoCo não analisa
   derruba a análise inteira e nenhum CSV é gravado. Não há correção geral no injetor (exigiria tratar a classe ou
   o agente).
4. **LOG4J2-410** (sem_saida, não resolvido): o `jacoco.exec` foi gravado (72 KB) e o `jaguar2.xml` tem conteúdo,
   mas o `jaguar2.csv` ficou vazio, e não há exceção do listener nos logs. Causa não identificada.

Limites da rodada:
- **ACCUMULO-2974:** o último resultado (`jaguar2=sem_saida`) foi gerado **antes** das correções 2 e 3 (pom efetivo
  multi-módulo e exclusão do `asm:asm` transitivo) e já usou as 2 retentativas permitidas. Não foi reexecutado.
- **FLINK-2874 e LOG4J2-410:** já usaram 1 retentativa cada (1 retentativa restante por bug), sem correção específica.
- O CSV do Jaguar 2 inclui os bugs que passaram pela correção de ASM; os demais bugs (4138, OAK-1731, FLINK-2763)
  rodaram com a configuração original, sem ASM-fix, e deram `ok`.

Contagem final (8 bugs): maven ok 8; jaguar2 ok 5 (4138, OAK-1731, FLINK-2763, 1661, 2928) e sem_saida 3 (2974,
LOG4J2-410, FLINK-2874); jaguar1 ok 8.

Commits com as correções: `2b05e8ec7` (lista), `8339261af` (ASM 9.1), `316c95037` (asm:asm -> org.ow2.asm),
`d938fbde5` (pom efetivo multi-módulo), `4d9dadc07` (exclusão do asm:asm transitivo).

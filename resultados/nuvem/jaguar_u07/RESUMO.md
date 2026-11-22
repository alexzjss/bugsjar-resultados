# Lote jaguar_u07 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:04:38+00:00
workers=3
nproc=4
Mem:              15           0          11           0           4          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37113 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37113 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:14:08+00:00
```

Tempo de relógio: 0.16 h; 9 bugs; 56.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 1 | 2.3 | 0.04 |
| flink | 3 | 3 | 3 | 3 | 3 | 0 | 4.6 | 0.23 |
| jackrabbit-oak | 1 | 1 | 1 | 1 | 1 | 0 | 4.9 | 0.08 |
| logging-log4j2 | 4 | 4 | 3 | 4 | 3 | 2 | 3.3 | 0.22 |
| **total** | **9** | **9** | **8** | **9** | **8** | **3** | **3.8** | **0.57** |

## Status por ferramenta

- status: ok 9
- jaguar2: ok 8, sem_saida 1
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_LOG4J2-56_3eb44094` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.004 s <<< FAILURE! - in org.apache.logging.log4j.LevelTest

## Diagnóstico do sem_saida (Jaguar 2) e correção

**Causa (confirmada em 4 de 5 casos).** O analisador do JaCoCo 0.8.7 (Jaguar 2) chama `org.objectweb.asm.ClassVisitor.<init>`
e recebe `IllegalArgumentException`, porque o classpath de teste traz um ASM antigo do próprio projeto (`asm-all` 5.0.x
em flink e `asm` 3.1 em accumulo) antes do ASM 9.1 que o JaCoCo espera. A exceção sai do `Jaguar.testRunFinished` e
aborta o `JaguarJUnitRunListener`: o `jaguar2.csv` e o `jaguar2.xml` ficam vazios (0 bytes) e o status vira `sem_saida`.
Evidência: `surefire-reports` com `Caused by: java.lang.IllegalArgumentException at org.objectweb.asm.ClassVisitor.<init>`
e o `surefire.test.class.path` de cada bug (FLINK-1951, FLINK-3267, FLINK-2515 com `asm-all-5.0.x`; ACCUMULO-2962 com `asm-3.1`).

**Correção (commits `da76a1726`, `aad036752`; branch `jaguar-u07`).** `ferramentas/nuvem/injetar_jaguar2.py` ganha
`--bootcp`, que põe `-Xbootclasspath/p:` com `asm`, `asm-commons`, `asm-tree` e `asm-analysis` 9.1 no argLine do teste.
`ferramentas/nuvem/rodar_bug_jaguar.sh` resolve essas jars com `dependency:get` no repositório do builder antes de
injetar. O injetor de `origin/main` não foi alterado.

**Reteste.** FLINK-1951 foi refeito antes do lote: `ok/ok/ok`, `jaguar2.csv` de 202 KB (antes, 0 bytes). FLINK-3267,
FLINK-2515 e ACCUMULO-2962 foram refeitos com a correção no lote final: os três ficaram `ok/ok/ok`.

**Não resolvido: LOG4J2-56 (`sem_saida`).** Não tem o conflito de ASM. O `jaguar2.xml` saiu (18 testes, 1 arquivo fonte) mas o
`jaguar2.csv` ficou vazio, e o único erro registrado é de teste (`No enum constant org.apache.logging.log4j.Level.Information`),
não do listener. A causa do CSV vazio não foi confirmada. Não foi refeito, porque a correção de ASM não muda o classpath dele.

**Observação sobre os bugs que já davam ok.** Os outros cinco (LOG4J2-234, LOG4J2-619, LOG4J2-668, OAK-2235) rodaram antes da
correção, com o injetor anterior (sem `-Xbootclasspath/p`). Como deram `ok/ok/ok`, não foram refeitos.

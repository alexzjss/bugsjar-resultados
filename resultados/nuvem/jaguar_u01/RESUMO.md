# Lote jaguar_u01 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:45:47+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35473 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35473 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:03:02+00:00
```

Tempo de relógio: 0.29 h; 9 bugs; 31.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 0 | 1.2 | 0.02 |
| flink | 5 | 5 | 5 | 5 | 5 | 1 | 7.2 | 0.60 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 1 | 4.9 | 0.24 |
| **total** | **9** | **9** | **9** | **9** | **9** | **2** | **5.7** | **0.86** |

## Status por ferramenta

- status: ok 9
- jaguar2: ok 9
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok


## Diagnóstico do sem_saida (Jaguar 2) e correção aplicada

**Causa.** Nas execuções anteriores, o Jaguar 2 analisava as classes em `testRunFinished`, dentro da JVM de teste do
Surefire, e falhava com `IllegalArgumentException` em `ClassVisitor.<init>` (ASM). O classpath de teste do projeto
trazia `org.ow2.asm:asm-all:5.0.4`, que vinha antes do `asm:9.1` que o JaCoCo 0.8.7 do Jaguar 2 precisa. Com o ASM
antigo na frente, o analisador do JaCoCo estourava com `Error while analyzing ...HDFSCopyFromLocal.class`, a JVM do
Surefire morria ("There was an error in the forked process"), e o listener não gravava `jaguar2.csv`. Os testes
rodaram normalmente (274 no FLINK-3513); só a gravação da saída falhava. Evidência: `surefire-reports/*.dump` e o
`classpath1.txt` do bug FLINK-3513 na branch `jaguar-j01`.

**Correção (commit `19a544f44` em `jaguar-u01`).** Os quatro jars do ASM 9.1 (`asm`, `asm-commons`, `asm-tree`,
`asm-analysis`) ficam em `ferramentas/jaguar2/asm/` e vão para o **bootclasspath** da JVM de teste, via `argLine`
(`-Xbootclasspath/p:...`), gerado por `injetar_jaguar2.py` (opção nova `--bootcp`). O `rodar_bug_jaguar.sh` copia os
jars para `/tmp/jaguar_tools/asm/`. A configuração do Surefire não mudou (uma JVM, testes em sequência, mesmo listener).
Não foi alterado o injetor de `origin/main`.

**Teste.** FLINK-3513 (flink-streaming-java), antes com `sem_saida`: agora Maven ok, jaguar2 ok, jaguar1 ok, 274 testes,
2 falhas, 210 s.

**Lote.** Os 9 bugs da frente rodaram com a correção: 9 ok nos três. A correção só afeta a rodada jaguar_u01 nesta
branch. Os lotes jaguar_j* e os outros não foram refeitos.

**Incidente operacional, sem efeito nos dados.** Um monitor de acompanhamento saiu cedo por causa de um padrão de
`pgrep` errado (`rodar_lote_jaguar.sh` em vez do processo `rodar_lote.sh`). O lote continuou normalmente; o monitor
foi rearmado com o padrão certo e não houve bug perdido nem repetido.

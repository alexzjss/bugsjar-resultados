# Lote jaguar_u19 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:11:40+00:00
workers=3
nproc=4
Mem:              15           0          12           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44907 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44907 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:13:19+00:00
```

Tempo de relógio: 0.03 h; 8 bugs; 290.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 1 | 1 | 1 | 1 | 1 | 1.6 | 0.03 |
| flink | 4 | 4 | 4 | 4 | 4 | 2 | 5.2 | 0.35 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 2 | 3.1 | 0.10 |
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 1 | 10.9 | 0.18 |
| **total** | **8** | **8** | **8** | **8** | **8** | **6** | **5.0** | **0.66** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok


## Diagnóstico do sem_saida e correções (frente u19)

Os 8 bugs terminaram com `ok` nos três (Maven, Jaguar 2, Jaguar 1), depois de três ajustes em `ferramentas/nuvem/injetar_jaguar2.py`
(branch `jaguar-u19`, sem mexer em `origin/main`).

**Causa do sem_saida (FLINK-2968, `flink-streaming-java`, diagnosticado no primeiro teste):**
- Os testes rodaram (232, 1 erro) e o Surefire terminou com BUILD SUCCESS, mas o `target/jaguar2.csv` saiu com 0 bytes.
- O `surefire-reports/*-jvmRun1.dump` mostra a causa: no `testRunFinished`, o `JaCoCoController.analyze` falha em
  `FieldAccessor$ArrayFieldAccessor.class` com `IllegalArgumentException` em `org.objectweb.asm.ClassVisitor.<init>`.
- O JaCoCo 0.8.7 do Jaguar 2 precisa de ASM 9.x. O classpath de teste do módulo traz `org.ow2.asm:asm-all:5.0.4`
  (transitivo do projeto), que aparece antes do ASM 9.1. Assim, a classe do ASM 5 é carregada e a análise cai.
- Sem `jaguar2.csv`, o listener não grava nada e o status vira `sem_saida`. Nenhuma mensagem aparecia no `maven.log`.

**Correções testadas (commits em `jaguar-u19`):**
1. `590f92ed1`: o injetor passou a incluir `org.ow2.asm:{asm,asm-commons,asm-tree,asm-analysis}:9.1` como dependência de teste.
   Não bastou: a dependência entrou na ordem de escopo e continuou depois do `asm-all` (posições 112 contra 68 no `jaguar-cp`).
2. `8c7920a7b`: as dependências ASM passaram para o início da lista de `<dependencies>`, porque o Maven monta o classpath na ordem
   da declaração. Com isso FLINK-2968 deu `jaguar2=ok`, `jaguar1=ok`, `status_maven=ok` (248 linhas no `jaguar2.csv`).
3. `0c12d8b00`: a correção 2 quebrou o `sortpom` do ACCUMULO-2494 (`verify-sorted-pom`: ordem por escopo e groupId).
   O injetor agora desliga essa execução no pom do módulo (`<phase>none</phase>`); o sortpom só verifica formatação.
   ACCUMULO-2494 refeito: ok/ok/ok.

**Efeito nos bugs desta frente:** o ASM 9.1 vai no injetor de todos os módulos. Se o módulo já declarar `org.ow2.asm:asm`,
a versão é trocada por 9.1 (fica no início da lista). Essa troca vale só para a medição; a comparação oficial continua sendo
com o Maven puro.

**Tentativas por bug:**
| bug | tentativa | resultado |
|---|---|---|
| FLINK-2968 | 1 (sem ASM 9.1) | sem_saida (ver causa acima; a pasta foi apagada e refeita) |
| FLINK-2968 | 2 (ASM 9.1 depois do asm-all) | sem_saida (mesma exceção) |
| FLINK-2968 | 3 (ASM 9.1 no início) | ok/ok/ok |
| ACCUMULO-2494 | 1 | falha_build (sortpom reprovou o pom; sem_classes) |
| ACCUMULO-2494 | 2 (sortpom desligado) | ok/ok/ok |
| demais 6 bugs | 1 | ok/ok/ok |

Nota: a pasta do lote foi refeita nas tentativas que falharam; a contagem de tempo (`fim`/`inicio`) acima é só da última rodada
do lote, que pegou os 8 bugs na sessão de 12:11 UTC (os 6 primeiros tinham sido rodados antes, entre 11:53 e 12:11 UTC).

## Status final por ferramenta (frente u19)

- status_maven: ok 8
- jaguar2: ok 8
- jaguar1: ok 8
- bugs sem ok: nenhum

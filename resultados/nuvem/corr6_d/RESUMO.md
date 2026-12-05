# corr6_d: LOG4J2-410 (Jaguar 2 inválido, `csv_vazio`)

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| LOG4J2-410_8f0c4871 | ok (13 testes, 1 erro = SerializeTest, igual à referência) | **válido** (25 linhas no CSV; antes 0) | válido (90 requisitos, rodada junto) | válido (já era, `j2fork_g03`, não refeito) |

## Causas (duas) e correções (bloco `LOG4J2-410` em `ferramentas/nuvem/ajustes_bug.sh`)

1. **Duas execuções do Surefire no `log4j-slf4j-impl`** (`default-test` e `test-optional`, esta só com `OptionalTest`). Cada execução é uma JVM e o
   listener do Jaguar 2 grava `target/jaguar2.csv` no fim da JVM: a 2ª (OptionalTest, passa) sobrescrevia o CSV da 1ª. O XML mostrava `fail=0 pass=1`.
   Correção: `JAGUAR_EXCLUI=**/OptionalTest.java` na rodada Jaguar/fork (Maven puro continua com as duas execuções).
2. **O teste que falha não cobre nenhuma linha.** `SerializeTest.testLogger` falha em `oos.writeObject(logger)` (`NotSerializableException`, igual à referência) e cria
   o logger num inicializador de campo. No JUnit 4 a instância do teste é criada antes de `testStarted`, então o listener do Jaguar 2 zera a cobertura depois
   do único código do módulo que o teste executaria: 0 linhas, `csv_vazio` (`fail=1 pass=12` mas sem `<line>`). Testado também `runOrder=reversealphabetical` (SerializeTest
   em JVM limpa) e exclusão de `LoggerTest`: continuava vazio, e `LoggerTest` quebra depois do `SerializeTest` (NPE no `@Before`), por isso foram descartados.

## Alterou código de teste? **SIM** (só na cópia de trabalho, registrado em `alteracoes.txt` do bug)

`log4j-slf4j-impl/src/test/java/org/apache/logging/slf4j/SerializeTest.java`: as atribuições dos campos `logger` e `xlogger` foram movidas do inicializador de campo
para o início de `testLogger()`. O teste verifica o mesmo e falha com a mesma exceção/linha (confirmado: 13 testes, 1 erro, o mesmo teste da referência). Efeito: o
`getLogger` passa a ser coberto pelo teste que falha. Sem essa alteração o CSV do Jaguar 2 é vazio por construção. A mudança vale para as rodadas Maven/Jaguar/fork que
passarem por `ajustes_bug.sh`; os resultados do fork já existentes (`j2fork_g03`) foram feitos sem ela e continuam válidos.

Saída: `resultados/nuvem/corr6_d/` (Jaguar 2 + Jaguar 1).

---
## Resumo automático do lote
# Lote corr6_d - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-05T16:08:33+00:00
workers=1
nproc=4
Mem:              15           0          12           0           3          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36455 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36455 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T16:08:45+00:00
```

Tempo de relógio: 0.00 h; 1 bugs; 300.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 0.2 | 0.00 |
| **total** | **1** | **1** | **1** | **1** | **1** | **0** | **0.2** | **0.00** |

## Status por ferramenta

- status: ok 1
- jaguar2: ok 1
- jaguar1: ok 1

## Bugs em que algum Jaguar não deu ok


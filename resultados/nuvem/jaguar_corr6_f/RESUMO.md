# Lote corr6_f - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-12-05T16:12:20+00:00
workers=1
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35913 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=35913 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T16:12:36+00:00
```

Tempo de relógio: 0.00 h; 1 bugs; 225.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| logging-log4j2 | 1 | 1 | 1 | 1 | 1 | 0 | 0.3 | 0.00 |
| **total** | **1** | **1** | **1** | **1** | **1** | **0** | **0.3** | **0.00** |

## Status por ferramenta

- status: ok 1
- jaguar2: ok 1
- jaguar1: ok 1

## Bugs em que algum Jaguar não deu ok


## Análise (corr6_f, LOG4J2-793)

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| LOG4J2-793_73400bfb | ok (inalterado) | **válido**: 1 linha no CSV (antes: vazio) | válido (60 itens, mesma rodada) | válido (j2fork_g20, 26x373; não reexecutado) |

**Causa.** O teste que falha (`LoggerTest.supportsCustomSLF4JMarkers`) termina em `ClassCastException` lançada por `Log4jLogger.getMarker`
(o `checkcast` que o patch corrige). O JaCoCo só marca o probe de um bloco quando ele termina normalmente; uma exceção implícita que atravessa
o método deixa todas as linhas sem cobertura, e o Jaguar 2 (que só lista linhas cobertas por teste que falha) saía com CSV vazio.

**Correções** (`ferramentas/nuvem/`):
1. `ajustes_bug.sh`, bloco só do LOG4J2-793: na cópia de trabalho, o `return` de `getMarker` é envolvido, na mesma linha (numeração preservada), em
   `try { ... } catch (RuntimeException e) { throw e; }`. Com um try/catch o JaCoCo marca a cobertura das linhas do bloco. Semântica idêntica.
   **Altera código de PRODUÇÃO (só na cópia de trabalho); o código de teste não foi alterado.** Registrado em `alteracoes.txt` do bug.
2. Defeito de contagem do CSV (afeta qualquer bug com 1 só linha): o CSV do Jaguar 2 não tem cabeçalho, mas `tem_j2` (`rodar_bug_jaguar.sh`,
   `rodar_bug_j2fork.sh`) exigia mais de 1 linha e `resumo_bug_jaguar.py`/`resumo_bug_j2fork.py` descontavam 1 linha de "cabeçalho". Agora conta
   todas as linhas não vazias.

Resultado do CSV: `org/apache/logging/slf4j/Log4jLogger,378,1,0,8,6,0.333333` (a linha do `getMarker` com o cast, 1 falha cobrindo, 8 passes).
Saída em `resultados/nuvem/jaguar_corr6_f/` (renomeada de `corr6_f` para que `validar_formatos.py` a leia).

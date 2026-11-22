# Lote jaguar_w12 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:01:53+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45477 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45477 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T05:44:31+00:00
```

Tempo de relógio: 1.71 h; 8 bugs; 4.7 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| jackrabbit-oak | 8 | 8 | 6 | 8 | 6 | 5 | 30.2 | 4.03 |
| **total** | **8** | **8** | **6** | **8** | **6** | **5** | **30.2** | **4.03** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 6, sem_saida 2
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_OAK-3872_c13708e3` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 22, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 3.024 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.blob.RDBBlobStoreTest
- `bugs-dot-jar_OAK-3897_94c6c575` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 2, Skipped: 0, Time elapsed: 0.077 s <<< FAILURE! - in org.apache.jackrabbit.oak.plugins.document.DocumentMKResetTest

## Estado por bug (final, com tentativas)

| bug | maven | jaguar2 | jaguar1 | tentativas e correções |
|---|---|---|---|---|
| OAK-3123 | ok | ok | ok | 1 |
| OAK-3333 | ok | ok | ok | 1 |
| OAK-3377 | ok | ok | ok | 1 |
| OAK-3411 | ok | ok | ok | 1 |
| OAK-3324 | ok | ok | ok | 1: timeout de 3600 s no Maven com Jaguar 2 e Jaguar 1 sem XML; 2: reexecutado com `TIMEOUT_S=7200` (1555 s, ok). Tentativa anterior em `_tentativas_anteriores/` |
| OAK-3510 | ok | ok | ok | 1: Jaguar 2 `sem_saida` falso (CSV com 1 linha, sem cabeçalho, e o critério exigia mais de uma linha); 2: reexecutado com o critério corrigido em `rodar_bug_jaguar.sh` (34 s, ok). Tentativa anterior em `_tentativas_anteriores/` |
| OAK-3872 | ok | sem_saida | ok | 1: sem `jaguar2.csv`; 2: relatórios do Surefire 2.22.2 forçado (tentativa 4 do pipeline), o listener não gravou nada. Sem correção aplicada além disso |
| OAK-3897 | ok | sem_saida | ok | 1: CSV vazio; 2: mesmo caso do OAK-3872 (Surefire 2.22.2 forçado). Sem correção aplicada além disso |

Observações:
- OAK-3872 e OAK-3897 têm `jacoco.exec` e BUILD SUCCESS com os testes do oak-core, mas o listener do Jaguar 2 não gerou CSV. A injeção não reportou erro (`injecao.err` vazio). A causa não foi identificada nos logs; fica registrada para investigação.
- Correção aplicada na rodada: o critério `tem_j2` de `rodar_bug_jaguar.sh` aceita CSV sem cabeçalho (commit `dc3530d89`). Os bugs que já tinham saída de mais de uma linha não mudam de status.
- Pasta `_tentativas_anteriores/`: primeira tentativa de OAK-3324 e OAK-3510, preservada integralmente.

# corr6_h: fork (matriz) em WICKET-16_6c5083b4 e WICKET-128_7e1000dd

| bug | Maven | Jaguar 2 | Jaguar 1 | fork (matriz) |
|---|---|---|---|---|
| WICKET-16_6c5083b4 | ok (corr5_b_maven e corr5_b) | ok (corr5_b, 6398 linhas) | ok (corr5_b) | **válido**: 446 testes x 22786 colunas, consistente |
| WICKET-128_7e1000dd | ok | ok (jaguar_b02) | ok (jaguar_b02) | **válido**: 485 testes x 23815 colunas, consistente |

**Causa:** não havia defeito novo. As causas (sem `pom.xml` na raiz; compiler-plugin 2.0.2 ignorando o javac 7; arquivo de teste não ASCII no WICKET-16) já tinham sido
corrigidas em `ajustes_bug.sh`/`rodar_bug_j2fork.sh` na rodada corr5 (ver `corr5_b_fork` e `corr5_e_fork`). Faltava só a matriz estar no formato da rodada:
`validar_formatos.py` só varre `jaguar_*` e `j2fork_*`, então ignorava `corr5_b_fork`/`corr5_e_fork`. Nenhuma alteração de script nesta frente; reexecutei
o lote com `rodar_lote_j2fork.sh corr6_h 1` (2 bugs, ~2 min, saída nesta pasta) e as duas matrizes saíram válidas de novo.

**Validação:** `validar_formatos.py` oficial não vê esta pasta (o CSV `dados/validacao_formatos.csv` não foi commitado). Com uma cópia do validador que também lê
`corr*_fork/` e `corr6_h/`, o fork fica `sim` nos 1158 bugs e nos 2 deste lote. Na validação oficial WICKET-16_6c5083b4 segue "falha_build/nao_rodou" só por
estar atrás de `lote1_*` (Maven antigo) e porque os resultados `corr5_b` não entram na varredura; Maven e Jaguar 1/2 estão `ok` nos `result.json` de corr5_b.
**Código de teste:** não foi alterado (`alteracoes.txt` de cada bug lista só o pom agregador e o locale).

## Saída automática do lote corr6_h - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-12-05T16:03:32+00:00
workers=1
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44487 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44487 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T16:05:47+00:00
```

Tempo de relógio: 0.04 h; 2 bugs; 53.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 2 | 2 | 2 | 2 | 2 | 1 | 1.1 | 0.04 |
| **total** | **2** | **2** | **2** | **2** | **2** | **1** | **1.1** | **0.04** |

## Status por ferramenta

- status: ok 2
- jaguar2: ok 2
- matriz: ok 2

## Bugs sem matriz ou com Jaguar 2 não ok


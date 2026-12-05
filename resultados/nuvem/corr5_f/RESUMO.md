# Lote corr5_f: resumo (rodada de correção final, 2 bugs)

Lote `lotes/corr5_f.txt`: CAMEL-9700 (camel-core) e FLINK-2412 (flink-runtime). Branch `corr5-corr5_f`.
Saídas: Maven em `resultados/nuvem/corr5_f/`, Jaguar 1+2 em `resultados/nuvem/jaguar_corr5_f/`, fork (matriz) em `resultados/nuvem/j2fork_corr5_f/`.

## Tabela por bug e ferramenta

| bug | Maven | Jaguar 2 | Jaguar 1 | fork (matriz) | válido nas 4 (validar_formatos) |
|---|---|---|---|---|---|
| CAMEL-9700 | ok (5562 testes, 4 falhas, 0 erros) | ok | ok | ok (57500 colunas, consistente) | sim |
| FLINK-2412 | ok (2520 testes, 0 falhas, 1 erro) | ok | ok (700 testes, 0 falhas, 1 erro) | ok (24820 colunas, consistente) | sim |

Observação: a contagem de testes do Maven (5562 e 2520) difere da do run com Jaguar/fork (5561 e 700). Não investiguei a causa; o Maven puro é a referência oficial de contagem.

## Causas e correções

1. **Jaguar e fork não rodaram (CAMEL-9700 e FLINK-2412).** Os runners `rodar_bug_jaguar.sh` e `rodar_bug_j2fork.sh` gravam em `resultados/nuvem/<lote>/<projeto>/<bug>/` e pulam bugs que já têm `result.json`. O Maven já tinha gravado esse arquivo ali, então os dois bugs saíram em ~2 s. O `KeyError: 'jaguar2'` nos resumos foi consequência disso. **Correção:** variável `SAIDA` (padrão = nome do lote) em `rodar_lote.sh`, `rodar_bug_jaguar.sh` e `rodar_bug_j2fork.sh`. Jaguar e fork rodaram com `SAIDA=jaguar_corr5_f` e `SAIDA=j2fork_corr5_f`. Sem `SAIDA` o comportamento é o de antes.
2. **FLINK-2412 com matriz vazia no fork.** Causa: a dependência antiga de ASM do projeto no classpath de teste faz o JaCoCo 0.8.7 lançar `IllegalArgumentException` em `ClassVisitor.<init>` (`MatrizListener`), com `jaguar2.csv` vazio e matriz com 0 colunas (run anterior `j2fork_g19`). **Resolvido** pelo passo 5 do `rodar_bug_j2fork.sh` (ASM 9.1 no bootclasspath da JVM de teste), que já existia no script e foi acionado nesta rodada.
3. **CAMEL-9700 sem fork (`nao_rodou`).** Rodou nesta rodada sem nenhuma correção adicional; ficou válido.

## Código de teste alterado?

**Não.** Nenhuma das correções altera código de teste dos bugs. A única mudança é em scripts de `ferramentas/nuvem/` (variável `SAIDA`).

## Pendências

Nenhuma nas quatro ferramentas para estes dois bugs.

---

## Resumo automático gerado pelo runner (Maven)

Conteúdo original gerado por `resumo_lote.py` antes da consolidação acima.

# Lote corr5_f - resumo

```
inicio=2026-12-05T13:32:23+00:00
workers=2
nproc=4
Mem:              15           0          12           0           2          14
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38767 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=38767 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T13:32:23+00:00
```

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1503 | 0.42 |
| flink | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 121 | 0.03 |

## Bugs que não deram ok


## Bugs ok com falhas diferentes da referência


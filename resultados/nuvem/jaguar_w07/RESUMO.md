# Lote jaguar_w07 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:01:30+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40315 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40315 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T05:17:54+00:00
```

Tempo de relógio: 1.27 h; 8 bugs; 6.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| camel | 3 | 3 | 3 | 3 | 3 | 1 | 59.3 | 2.97 |
| commons-math | 3 | 3 | 3 | 3 | 3 | 2 | 8.0 | 0.40 |
| flink | 2 | 2 | 0 | 2 | 0 | 0 | 11.1 | 0.37 |
| **total** | **8** | **8** | **6** | **8** | **6** | **3** | **28.0** | **3.74** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 6, sem_saida 2
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_FLINK-1496_0a4c7694` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.34 s <<< FAILURE! - in org.apache.flink.runtime.io.network.api.reader.BufferReaderTest
- `bugs-dot-jar_FLINK-1705_5308ac83` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.018 s <<< FAILURE! - in org.apache.flink.runtime.instance.InstanceConnectionInfoTest

## Estado por bug (Maven, Jaguar 2, Jaguar 1)

| projeto | bug | maven | jaguar2 | jaguar1 | testes | falhas | erros | obs |
|---|---|---|---|---|--:|--:|--:|---|
| camel | bugs-dot-jar_CAMEL-7478_69b00a31 | ok | ok | ok | 4959 | 9 | 7 |  |
| camel | bugs-dot-jar_CAMEL-7611_e30f1c53 | ok | ok | ok | 5014 | 12 | 5 |  |
| camel | bugs-dot-jar_CAMEL-9480_0ead2cac | ok | ok | ok | 5492 | 3 | 6 |  |
| commons-math | bugs-dot-jar_MATH-377_c640932d | ok | ok | ok | 2263 | 1 | 0 |  |
| commons-math | bugs-dot-jar_MATH-738_f64b6a90 | ok | ok | ok | 4261 | 2 | 28 | Jaguar 1: BetaTest.class removido (inicialização estática falha; ver AJUSTES.md). Tentativas 1 e 2 em subpastas. |
| commons-math | bugs-dot-jar_MATH-835_63a48705 | ok | ok | ok | 3968 | 2 | 0 |  |
| flink | bugs-dot-jar_FLINK-1496_0a4c7694 | ok | sem_saida | ok | 535 | 1 | 0 | Jaguar 2 sem_saida: NPE do JaCoCo em RegularPactTask.class (ver DIAGNOSTICO.md). Sem correção. |
| flink | bugs-dot-jar_FLINK-1705_5308ac83 | ok | sem_saida | ok | 562 | 3 | 0 | Jaguar 2 sem_saida: mesma causa (RegularPactTask.class) e TimeoutException de 20 s. Sem correção. |

## Observação sobre resultados.csv

MATH-738 aparece 3 vezes no `resultados.csv` (uma por tentativa, na ordem em que rodaram).
A linha válida é a da tentativa 3 (a última; `result.json` da pasta final).

## Ajustes feitos nesta rodada

- `lotes/jaguar_w07.txt`: cópia de `lotes/rodada4/jaguar_w07.txt` (o runner lê `lotes/<lote>.txt`).
- MATH-738: ajuste do Jaguar 1 (remoção de `BetaTest.class` da cópia de test-classes), feito por um script de scratchpad. O `rodar_bug_jaguar.sh` e o injetor da main não foram alterados.
- Nenhuma alteração em `resultados/` de outros lotes.

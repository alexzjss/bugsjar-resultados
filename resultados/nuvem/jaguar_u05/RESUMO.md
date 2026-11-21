# Lote jaguar_u05 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:45:06+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36325 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=36325 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:44:25+00:00
```

Tempo de relógio: 0.99 h; 9 bugs; 9.1 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 2 | 0 | 1 | 30.9 | 1.03 |
| flink | 2 | 2 | 0 | 2 | 0 | 1 | 9.6 | 0.32 |
| jackrabbit-oak | 2 | 2 | 1 | 2 | 1 | 0 | 19.0 | 0.63 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 0 | 4.2 | 0.21 |
| **total** | **9** | **9** | **4** | **9** | **4** | **2** | **14.6** | **2.19** |

## Status por ferramenta

- status: ok 9
- jaguar2: sem_saida 5, ok 4
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1732_941e3cb1` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 71.534 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.AccumuloInputFormatTest
- `bugs-dot-jar_ACCUMULO-2857_9fcca2ed` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 10, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.151 s <<< FAILURE! - in org.apache.accumulo.core.util.shell.ShellTest
- `bugs-dot-jar_FLINK-2412_a56aad74` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 4, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.047 s <<< FAILURE! - in org.apache.flink.runtime.io.network.partition.SpillableSubpartitionTest
- `bugs-dot-jar_FLINK-2734_8b40bb7a` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.002 s <<< FAILURE! - in org.apache.flink.streaming.util.keys.ArrayKeySelectorTest
- `bugs-dot-jar_OAK-1093_d7f0f180` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 30, Failures: 0, Errors: 3, Skipped: 0, Time elapsed: 3.524 s <<< FAILURE! - in org.apache.jackrabbit.oak.jcr.query.QueryTest

## Diagnóstico do sem_saida e correções (branch jaguar-u05)

Primeira rodada do lote: 9 bugs, Maven ok em todos, Jaguar 1 ok em todos, Jaguar 2 sem_saida em 5.
Estado final: Jaguar 2 ok em 5 (incluindo OAK-1093 na 2ª tentativa), sem_saida em 4.

### Correções aplicadas (testadas)

1. **Várias execuções do Surefire sobrescreviam o jaguar2.csv** (causa geral, confirmada em LOG4J2-1062 da
   rodada j01: `jaguar2.csv` vazio e `jaguar2.xml` com `pass=1`, da última execução). Correção
   (commit `cd4fdd20c`): cada execução vira uma rodada do Maven (`-Djaguar2.skip.<id>=false`, as outras `true`),
   os CSVs das rodadas são somados por (classe, linha) com `ferramentas/nuvem/merge_jaguar2_csv.py` e a suspeição
   é recalculada (Ochiai, `ef/sqrt((ef+nf)(ef+ep))`, conferida nas linhas de referência). Teste: LOG4J2-1062
   sem_saida -> ok (19 linhas). Nenhum bug deste lote tem mais de uma execução; o caminho é o mesmo com uma rodada.

2. **Heap do fork pequeno demais para o listener** (OAK-1093: `-Xmx512m`, 1359 testes rodaram, o CSV ficou vazio
   porque a análise do listener roda no mesmo fork no fim e estourou `OutOfMemoryError`). Correção
   (commit `93d8f9a8c`): `JAGUAR_XMX` (ou `--xmx` do injetor) acrescenta um `-Xmx` depois do original (o último
   vale). Rodada com `JAGUAR_XMX=2g`: ok, 707 linhas de CSV, 1596 testes, 3 erros (os mesmos da rodada Maven pura
   que o Maven já tinha). O bug foi refeito (pasta e linha anteriores apagadas, como manda o CLAUDE do lote).
   Atenção: é um desvio da configuração do projeto (heap maior só no run do Jaguar 2); comparar com o Maven puro.

### sem_saida ainda não resolvidos (diagnóstico)

| bug | causa observada | tentativas | situação |
|---|---|---|---|
| flink FLINK-2734_8b40bb7a | o listener do Jaguar 2 falha na análise de `FieldAccessor$ArrayFieldAccessor.class` (`ArrayIndexOutOfBoundsException` na análise, o Surefire reporta `TestSetFailedException`); o CSV não é gravado | 1 (4 rodadas: 2.22.2 forçado) | erro no analisador do Jaguar 2 sobre o bytecode da classe; não corrigido |
| flink FLINK-2412_a56aad74 | mesma família: `Error while analyzing .../AkkaUtils$$anonfun$retry$1.class` (classe gerada pelo Scala) | 1 | erro no analisador sobre classes geradas pelo Scala; não corrigido |
| accumulo ACCUMULO-2857_9fcca2ed | o fork morre (`VM terminated without saying goodbye` na 1ª tentativa; depois só avisos do JaCoCo `ClassProbesVisitor ... ClassVisitor as super class`): conflito de versão do ASM no classpath de teste com o agente JaCoCo 0.8.7 | 1 | não corrigido |
| accumulo ACCUMULO-1732_941e3cb1 | os testes precisam de um ZooKeeper em localhost (`Failed to connect to zookeeper (localhost)`), que não roda no container; o fork morre depois | 1 | ambiente (falta ZooKeeper), não é do Jaguar; não corrigido |

Não alterei o injetor de origin/main. Todas as correções estão só nesta branch.

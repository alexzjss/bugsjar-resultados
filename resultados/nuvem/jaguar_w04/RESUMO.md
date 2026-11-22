# Lote jaguar_w04 (rodada 4): estado final

Branch `jaguar-w04`. 8 bugs do ACCUMULO. Resultado final da tentativa 3 (a que está gravada na raiz desta pasta).

| bug | maven | jaguar2 | jaguar1 |
|---|---|---|---|
| ACCUMULO-2899_31aea2ad | ok | sem_saida | ok |
| ACCUMULO-2952_11d11e0d | ok | sem_saida | ok |
| ACCUMULO-2962_2fd7633f | ok | sem_saida | ok |
| ACCUMULO-2974_5eceb10e | ok | sem_saida | ok |
| ACCUMULO-3015_f848178e | ok | sem_saida | ok |
| ACCUMULO-3055_94c2a31f | ok | sem_saida | ok |
| ACCUMULO-3077_17654199 | falha_build (testes falhando) | sem_saida | ok |
| ACCUMULO-3143_ddd2c3bc | ok | sem_saida | ok |

**Jaguar 2 não produziu saída em nenhum dos 8 bugs.** Causa observada (não resolvida):
- A JVM do Surefire (fork) quebra com `class org.jacoco.core.internal.flow.ClassProbesVisitor has interface
  org.objectweb.asm.ClassVisitor as super class`: há um ASM antigo (asm 3.1, transitivo do projeto) no classpath
  de execução. O listener do Jaguar 2 nunca roda, por isso `jaguar2.csv` e `jaguar2.xml` ficam vazios (0 bytes),
  mesmo com `jacoco.exec` gravado.
- Correções tentadas (duas, o limite combinado):
  1. `fixar_asm.py` com `JAGUAR_PIN_ASM=1`: asm/asm-commons/asm-tree/asm-analysis 9.1 como dependências diretas de teste.
     O primeiro modo de inserção fazia o `maven-sortpom-plugin` (verify) falhar: os 8 bugs quebraram no build.
  2. Inserção na posição ordenada (scope, groupId, artifactId). Com isso o build volta a passar, mas o erro do
     fork continua: o asm 3.x ainda entra no classpath de execução por algum caminho que a dependência direta não
     cobre. Não investigado além disso.
- Tentativas arquivadas, sem apagar nada: `_tentativa1/` (sem pin, Jaguar 2 sem saída), `_tentativa2/` (pin
  inserido fora de ordem, build quebrado em todos os bugs). Esta raiz é a tentativa 3.

**Maven:** 7 ok. ACCUMULO-3077 termina em falha de build por falhas de teste do próprio projeto (nenhum teste
de Jaguar envolvido). Os demais têm falhas/erros de teste isolados (ver `resultados.csv`), o build passa.

**Jaguar 1:** ok em todos os 8 bugs (`control-flow-1.xml` gerado).

Para retomar o Jaguar 2: descobrir de onde vem o asm 3.1 no classpath do fork (ex.: `mvn dependency:tree` do módulo
e `-Dsurefire` com o classpath efetivo) e fixar essa dependência também.

---

## Resumo gerado pelo runner (tentativa 3)

# Lote jaguar_w04 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:13:18+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43015 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T04:20:26+00:00
```

Tempo de relógio: 0.12 h; 8 bugs; 67.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 8 | 7 | 0 | 8 | 0 | 3 | 2.0 | 0.26 |
| **total** | **8** | **7** | **0** | **8** | **0** | **3** | **2.0** | **0.26** |

## Status por ferramenta

- status: ok 7, falha_build 1
- jaguar2: sem_saida 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.053 s <<< FAILURE! - in org.apache.accumulo.server.master.balancer.DefaultLoadBalancerTest
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.007 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 6, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 0.006 s <<< FAILURE! - in org.apache.accumulo.server.fs.VolumeManagerImplTest
- `bugs-dot-jar_ACCUMULO-3015_f848178e` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.022 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.RangeInputSplitTest
- `bugs-dot-jar_ACCUMULO-3055_94c2a31f` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 7.457 s <<< FAILURE! - in org.apache.accumulo.minicluster.MiniAccumuloClusterStartStopTest
- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.002 s <<< FAILURE! - in org.apache.accumulo.core.client.mapreduce.InputTableConfigTest

# Lote jaguar_w03 (rodada 4): Maven, Jaguar 2 e Jaguar 1 em 8 bugs do Accumulo

Branch: `jaguar-w03`. Lista: `lotes/rodada4/jaguar_w03.txt`. Pipeline: `ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_w03 3`.
Ambiente: 4 vCPUs, 15 GB, JDK 8 (javac 8), Maven 3.9.11 (fallbacks: Maven 3.8.8 e javac 7 não foram necessários).
Início 04:02 UTC, fim 05:03 UTC (1,02 h de relógio; 8 bugs; ~7,9 bugs/hora).

## Estado por bug

| bug | módulo | maven | jaguar2 | jaguar1 | testes | falhas | erros | tentativas | segundos |
|---|---|---|---|---|--:|--:|--:|--:|--:|
| ACCUMULO-218_15476a0d | src/core | ok | **ok** | timeout | 284 | 2 | 0 | 2 | 3655 |
| ACCUMULO-218_3d55560a | src/core | ok | **ok** | timeout | 270 | 2 | 0 | 2 | 3659 |
| ACCUMULO-2487_f2920c26 | core | ok | sem_saida | **ok** | 601 | 3 | 2 | 3 | 223 |
| ACCUMULO-2671_17344890 | core | ok | sem_saida | **ok** | 634 | 1 | 1 | 3 | 188 |
| ACCUMULO-2713_6138a80f | core | ok | sem_saida | **ok** | 635 | 2 | 0 | 3 | 217 |
| ACCUMULO-2742_1f7dd2d5 | core | ok | sem_saida | **ok** | 640 | 2 | 0 | 3 | 220 |
| ACCUMULO-2748_ff8c2383 | core | ok | sem_saida | **ok** | 412 | 1 | 1 | 4 | 150 |
| ACCUMULO-2857_9fcca2ed | core | ok | sem_saida | **ok** | 413 | 2 | 0 | 4 | 150 |

Totais: maven ok 8/8; jaguar2 ok 2/8; jaguar1 ok 6/8; Jaguar 2 e Jaguar 1 ok ao mesmo tempo em 0/8 (os 218 têm Jaguar 2 ok e Jaguar 1 em timeout).

## Causas das falhas

**Jaguar 2 `sem_saida` (6 bugs: 2487, 2671, 2713, 2742, 2748, 2857).** Os testes rodam, o agente do JaCoCo grava
`jacoco.exec`, mas o listener não grava `jaguar2.csv` (fica com 0 bytes). Em todos, o `*.dump` do Surefire tem:

```
java.lang.IncompatibleClassChangeError: class org.jacoco.core.internal.flow.ClassProbesVisitor
  has interface org.objectweb.asm.ClassVisitor as super class
  at ...JaCoCoController.analyze(JaCoCoController.java:166) ... JaguarJUnitRunListener.testRunFinished
```

Causa: o classpath de testes do módulo tem `asm:asm:3.1` (ASM 3.x, em que `ClassVisitor` é interface), que chega como
dependência transitiva. O JaCoCo 0.8.7 do Jaguar 2 usa ASM 9.1 e falha ao analisar as classes. No módulo `start` o caminho
é `hadoop-minicluster:2.2.0 (test) → hadoop-common (test-jar) → jersey-server:1.9 → asm:asm:3.1`; o `core` também recebe o jar.
Em `resultados/.../jaguar2/` os CSVs ficam vazios, mas `jacoco.exec` (~12 KB) tem a cobertura.

**Jaguar 2 ok em 218 (2 bugs).** Mesma receita, sem o asm 3.1 no classpath. `jaguar2.csv` com ~53 KB.

**Jaguar 1 `timeout` em 218 (2 bugs).** A análise chega ao fim ("Time to collect data", 60 testes), a JVM não sai e o
`.jaguar/control-flow-1.xml` nunca é gravado. Estourou o limite de 3600 s. O mesmo `timeout` aparece no Jaguar 1 dos
lotes anteriores (`jaguar_t09`, `jaguar_j13`, em `dados/estado_bugs.csv`).

## Tentativas e correções

| bug | tentativa | resultado |
|---|---|---|
| todos | 1: Maven 3.9 + javac 8 + Jaguar 2 (injeção do `injetar_jaguar2.py`, sem mudança) | 218: csv ok. Os outros seis: csv vazio |
| 2487, 2671, 2713, 2742, 2748, 2857 | 4: Surefire 2.22.2 forçado (a versão do projeto era 2.12.4 ou 2.16) | sem efeito: mesmo `IncompatibleClassChangeError` |
| 2748, 2857 | 5: `classpathDependencyExcludes` `asm:asm` no Surefire injetado (pipeline temporário, revertido) | sem efeito: o `asm-3.1` continuou no classpath de testes e o erro se repetiu |
| 2487 (teste) | 5 em lote de teste separado (`jaguar_w03_teste`, removido depois) | mesmo resultado; confirmou que a exclusão no Surefire não pega o asm transitivo |
| 218 x2 | nenhuma: deixei o limite de 3600 s do Jaguar 1 agir | `timeout` |

Por que parou: o asm 3.1 entra por dependência de outro módulo do reactor (`start`/`test`). Excluí-lo de verdade exige
`<exclusions>` no `hadoop-minicluster` (ou um override de versão do ASM) nos POMs do projeto, fora do que o injetor
faz. Isso mudaria os testes em relação à referência. Não apliquei: fica como pendência.
O injetor (`injetar_jaguar2.py`) não foi alterado. A alteração temporária do `rodar_bug_jaguar.sh` foi revertida.

## Pendências sugeridas

1. Os seis bugs sem Jaguar 2 precisam de um tratamento específico para o asm 3.1 (exclusões no hadoop-minicluster do
   projeto, ou pin de `asm` 9.x no módulo). Testar antes em um bug, comparando os testes falhando com a referência.
2. O Jaguar 1 dos 218 trava depois de coletar os dados. Ver se o processo sai depois de gravar o XML, ou fechar com
   `System.exit` depois de `control-flow` (é um problema de encerramento, não de cobertura).

## Arquivos

- `resultados.csv`: uma linha por bug. `ambiente.txt`: CPUs, RAM, Java e Maven.
- `accumulo/<bug>/`: `result.json`, `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`, `tentativas.txt`,
  `jaguar2/` (csv, xml, jacoco.exec, pom.diff, injeção, effective-pom) e `jaguar1/` (log, classpath, comando, testes).
  Nos seis bugs com retry, `maven_surefire_projeto.log.gz` e `surefire-reports_surefire_projeto.tar.gz` guardam a
  tentativa 1 do projeto, e `surefire-reports.tar.gz` é a última tentativa (com o `*.dump` do conflito).

# Análise de formatos e de falhas (Maven, Jaguar 1, Jaguar 2, fork) — 2026-12-04

Fonte: todos os `result.json` e arquivos de saída de `resultados/nuvem/` (1270 execuções Maven, 1647 Jaguar, 1156 fork) conferidos por
[`ferramentas/consolidacao/validar_formatos.py`](../ferramentas/consolidacao/validar_formatos.py), que abre os arquivos (não confia no campo `status`)
e grava [`dados/validacao_formatos.csv`](../dados/validacao_formatos.csv). Plano de reexecução: [`prompts/correcao_plano.md`](../prompts/correcao_plano.md).

## 1. Os formatos batem?

**Estrutura: sim.** O `result.json` tem exatamente as mesmas chaves em todas as execuções de cada ferramenta (1 variante em 1270 Maven, 1 em 1647 Jaguar,
1 em 1156 fork); `maven.log`, `tests.tsv`, `surefire-reports.tar`, `ref_test-results.txt`, `developer-patch.diff`, `checkout.log` existem em todas. O que varia
é o esperado: `jaguar2/*.csv|xml`, `jaguar1/control-flow-N.xml` e `jaguar2/coverageMatrix*` só existem quando a ferramenta produziu saída; bugs multimódulo
gravam `jaguar2_<módulo>.csv` e `coverageMatrix_<módulo>.txt`.

**Conteúdo: o campo `status` superestima o que presta.** Contagem sobre os 1071 bugs com Maven ok:

| projeto | bugs | Maven ok | J1 válido | J2 válido | fork válido | fork parcial |
|---|--:|--:|--:|--:|--:|--:|
| accumulo | 98 | 95 | 82 | 74 | 58 | 2 |
| camel | 147 | 123 | 123 | 123 | 122 | 0 |
| commons-math | 147 | 147 | 147 | 147 | 147 | 0 |
| flink | 70 | 69 | 69 | 55 | 37 | 0 |
| jackrabbit-oak | 278 | 229 | 229 | 223 | 222 | 0 |
| logging-log4j2 | 81 | 81 | 57 | 51 | 74 | 24 |
| maven | 48 | 48 | 48 | 48 | 48 | 0 |
| wicket | 289 | 279 | 273 | 266 | 254 | 0 |
| **total** | **1158** | **1071** | **1028** | **987** | **962** | **26** |

Só **908** bugs têm as quatro ferramentas válidas e completas (o relatório anterior dizia 900 usando o `status`, ver abaixo).

Divergências entre `status` e o conteúdo dos arquivos:

| ferramenta | `status` diz | arquivo diz | bugs | o que é |
|---|---|---|--:|---|
| fork | `matriz=ok` (1009) | válida 962 | 47 | **39** matrizes sem nenhuma coluna de código (a análise do JaCoCo falhou: cada linha tem só `+`/`-`, não há `coverageMatrix.colunas.txt`): flink 32, log4j2 4, wicket 2 (+1); **8** do oak com mais linhas que nomes de teste (1 a 11 linhas finais de 1 campo; 6 delas são só sobra no fim, 2 têm linha irregular no meio) |
| fork | `matriz=ok` | válida mas **parcial** | 26 | execução bateu o timeout (5 h/2 h): formato certo, mas só os testes que rodaram até ali (log4j2 24, accumulo 2) |
| fork | contagens 0 no `result.json` | matriz válida | 9 | multimódulo: o resumo só lê `coverageMatrix.txt`, não `coverageMatrix_<mod>.txt`; os arquivos estão certos |
| Jaguar 2 | `ok` (990) | válido 987 | 3 | **WICKET-3510, 3598, 5204**: `jaguar2.csv` com vírgula decimal (`...,0,353553`, 8 campos em vez de 7). Os testes do wicket trocam o `Locale` padrão da JVM e o Jaguar 2 formata a suspeição com ele |
| Jaguar 1 | `ok` (1030) | válido 1028 | 2 | WICKET-16 (sem XML) e WICKET-5102 (XML sem nenhum `<requirements>`) |

Os 9 arquivos defeituosos recuperáveis foram refeitos em `resultados/derivados/` (originais intactos) por
[`reparar_saidas.py`](../ferramentas/consolidacao/reparar_saidas.py): 3 CSVs do wicket (junta os dois últimos campos com `.`) e 6 matrizes do oak (descarta as linhas
finais sem colunas, deixando linhas = nomes).

Outros pontos de dados: `dados/estado_bugs.csv` contava lotes `j2fork_*` como se fossem Maven puro (sem efeito hoje, mas errado) e desempatava lotes de
retry pelo nome; o `README.md` ainda mostra o estado de 15/11. Corrigido o primeiro em `estado_bugs.py`/`dados_ferramentas.py`.

## 2. O que deu errado, por causa (bugs com Maven ok, última execução)

| causa | Jaguar 2 | Jaguar 1 | fork | correção | testada? |
|---|--:|--:|--:|---|---|
| **Conflito ASM** (ASM 3.x do projeto no classpath de teste × ASM 9 do JaCoCo 0.8.7: `IncompatibleClassChangeError`, ou NPE/`Error while analyzing` quando a análise recebe classe mal lida) | accumulo 19, log4j2 1, **flink 14**, wicket 2 | — | accumulo 38, flink 28+4, log4j2 3+4, wicket 2 | ASM 9.1 no `-Xbootclasspath/a` **no `argLine` do Surefire** (passo 5 dos scripts; `ferramentas/jaguar2/asm91/`) | **sim**: ACCUMULO-1986 (fork e Jaguar), FLINK-2968 e **FLINK-1496** (o do NPE, classificado como "JaCoCo não analisa"), eram sem matriz e agora geram ranking e matriz consistentes |
| **log4j2: `SMTPAppenderTest` trava** (porta fixa 8199, dumbster) | 23 timeouts + 6 sem saída | 23 `NoClassDefFoundError` (cascata: o Maven morreu por timeout antes do `dependency:build-classpath`) | 22 timeouts de 2 h–5 h | trocar a porta na cópia de trabalho, bug por vez. O `find` do fork exigia `log4j-core` no caminho e **nunca achou o módulo `core` dos bugs antigos**; corrigido e levado ao script do Jaguar | **sim**: LOG4J2-139 (era timeout no J2 e NoClassDef no J1): Maven, J2 e J1 `ok` em 170 s |
| **wicket: `package junit.framework does not exist`** (e `Módulo não encontrado`/plugin do compilador) | 2+2+1 | 2+2 | 18+3+2 | **causa raiz achada no injetor**: com JUnit < 4 herdado do pai, `injetar_jaguar2.py` declarava `junit:4.12` com `scope test`, rebaixando o escopo `compile` herdado, e o código principal (`DiffUtil`, `ClassStreamHandler`…) perdia o JUnit. Agora mantém o escopo efetivo. Além disso o `javac 7` do `preparar_jaguar.sh` extraía `jvm.cfg` quebrado ("no known VMs"), o que desligava a tentativa 3 | **sim**: WICKET-1619 (falhava em todas as ferramentas): 722 testes, matriz 722 × 31040 |
| **oak sem Maven**: `jackrabbit-api:2.6-SNAPSHOT` etc. inexistentes | 49 sem rodar | 49 | 49 | `ajustes_bug.sh` passa `-Djackrabbit.version=<release>` (2.6-SNAPSHOT→2.6.0 …) | **sim**: OAK-135 no Maven puro (461 testes, 40 s), no Jaguar (J2 e J1 ok) e no fork (matriz 181 × 3213) |
| **oak: `OutOfMemoryError`** (heap / GC overhead) | 6 | — | 8 | passo 6: repete com `-Xmx6g` na JVM de teste (1 worker) | **não resolvido**: OAK-1081 com `-Xmx6g` ainda dá `Java heap space` em testes isolados (tentativa de 40 min interrompida); o passo 6 funciona, mas 6 GB pode não bastar. Detalhe no plano |
| **Jaguar 1 do accumulo**: timeout 1 h ou SIGTERM | — | 13 | — | `J1_TIMEOUT_S` 1 h → 3 h | não (só mudança de limite) |
| **camel no Maven**: `cannot access InitializingBean` (21), POM pai `camel-parent:2.6-SNAPSHOT` (3) | — | — | — | sem correção ainda; hipóteses no bloco D de `prompts/correcao_frentes.md` | não |
| `Sem saída` sem erro no log (log4j2 6, accumulo 1, wicket 3) | 10 | 2 | — | provavelmente as mesmas causas acima (ASM/timeout), a reexecução diz | — |
| Teste reflexivo do camel vê `$jacocoData` | — | — | 10 (matriz **gerada**; ranking vazio) | nenhuma (limitação do agente JaCoCo); a matriz é válida | — |

Maven (87 falhas): oak 49 (SNAPSHOT do Jackrabbit, **corrigido**), camel 24 (compilação 21, POM pai 3, **sem correção**), wicket 10 (POM pai 4, módulo 2,
compilador 2, compilação 2: o `javac 7` quebrado do ambiente pode ter escondido bugs corrigíveis, reexecutar diz), accumulo 3 e flink 1 (artefatos
inexistentes: `google-collections:1.0`, `commons-codec:1.5`, `clj-time:0.4.1`; sem correção).

## 3. Mudanças no repositório (nenhuma altera dado já gravado)

- `ferramentas/jaguar2/asm91/`: ASM 9.1 (asm, commons, tree, analysis, util; SHA-1 conferido no Maven Central).
- `ferramentas/nuvem/injetar_jaguar2.py`: escopo efetivo do junit; `--asm-bootcp`; `--argline-extra`.
- `ferramentas/nuvem/rodar_bug_jaguar.sh` e `rodar_bug_j2fork.sh`: passo 5 (ASM), passo 6 (heap), SMTP do log4j2 também no Jaguar e para o módulo `core`,
  `ajustes_bug.sh`; `J1_TIMEOUT_S`=3 h. `rodar_bug.sh`: `ajustes_bug.sh`.
- `ferramentas/nuvem/ajustes_bug.sh` (novo): `jackrabbit.version`. `preparar_jaguar.sh`: `jvm.cfg` do JDK 7.
- `ferramentas/consolidacao/`: `validar_formatos.py`, `reparar_saidas.py`, `gerar_lotes_correcao.py` (novos); `estado_bugs.py`, `dados_ferramentas.py` (lotes `corr`).
- `dados/validacao_formatos.csv`, `dados/plano_correcao.csv`, `lotes/*_c*.txt`, `lotes/investigar_camel_maven.txt`, `resultados/derivados/`, pilotos em
  `resultados/nuvem/teste_asm*/` (provas acima).
- Aviso: **não edite um script de bug enquanto há lote rodando**: o bash lê o script aos poucos e a execução corrompe (aconteceu num piloto desta sessão).

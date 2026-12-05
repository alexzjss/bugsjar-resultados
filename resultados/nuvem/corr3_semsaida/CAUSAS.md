# Jaguar 2 `sem_saida` (jaguar2.csv vazio): causa por bug — 2026-12-05

Lote: `lotes/corr3_semsaida.txt` (Jaguar 2 + Jaguar 1, `resultados/nuvem/corr3_semsaida/`) e `corr3_semsaida_fork` (fork c3nt4ur1, `resultados/nuvem/corr3_semsaida_fork/`).

## Regra que explica o sintoma
O Jaguar 2 só escreve no `jaguar2.csv` as linhas cobertas **por pelo menos um teste que falha** (`cef>0`; o XML lista todos os `<sourcefile>` do módulo, mas
só põe `<line>` nessas linhas). CSV vazio significa que **nenhum teste que falha cobriu uma linha de `<módulo>/target/classes`**. O `jacoco.exec` não vazio
não contradiz isso: o arquivo gravado no fim da JVM só tem a cobertura posterior ao último `reset()` (o listener zera a cada teste), por isso ele não serve
para diagnóstico (com ele abrimos 579 classes com probes em OAK-1789 e nenhuma do `oak-upgrade`/main). A hipótese 4 (sem `-g`) foi descartada: as classes têm `LineNumberTable`.
Ferramentas de diagnóstico usadas: leitor do `jacoco.exec` + `Analyzer` do JaCoCo 0.8.7, e um `RunListener` espião (`getExecutionData(false)` a cada teste) antes do listener do Jaguar.

## Causas
| grupo | bugs | causa raiz | correção |
|---|---|---|---|
| **A. fixture compartilhada** (hipótese 1) | OAK-1789, OAK-2047 ×2 | `AbstractRepositoryUpgradeTest.upgradeRepository()` (`@Before`) só faz `RepositoryUpgrade.copy` (onde está o patch) se o campo **estático** `targetRepository == null`, ou seja, só no 1º teste de cada classe. O teste que falha (`verifyVersionHistory`, `verifyPrivileges`) não é o 1º, só lê o repositório já copiado (código do oak-core, outro módulo): cobre 0 linhas do `oak-upgrade`. Prova: o mesmo teste sozinho (`-Dtest=RepositoryUpgradeTest#verifyVersionHistory`) gera CSV de 469 linhas (547 no OAK-2047). | **Passo 9** dos scripts: se o CSV sai vazio e existe esse arquivo, a cópia de trabalho troca `if (targetRepository == null)` por `if (true)` (fixture a cada teste, mesma semântica, mais lento) e repete. Registrado em `alteracoes.txt`. Resultado: CSV com 463/543/540 linhas, 392/259/256 delas nos arquivos do patch. |
| **B. PowerMock** (hipótese 2/3) | ACCUMULO-3383, FLINK-2802 | Os testes usam `@RunWith(PowerMockRunner.class)`. O `MockClassLoader` define as classes **sem CodeSource**, e o agente do JaCoCo (opção `inclnolocationclasses=false`, padrão) não instrumenta classes sem localização: o espião mostrou 0 classes de `org/apache/accumulo/start` com probes em cada teste (até a classe de teste), contra 405 classes com probes depois da correção. | **Passo 8**: se o CSV sai vazio e o módulo usa PowerMock, repete com o agente em `inclnolocationclasses=true` (opção nova `--agent-opts` do `injetar_jaguar2.py`). FLINK-2802: CSV com 272 linhas, 25 nos arquivos do patch. **ACCUMULO-3383: parcial**: o CSV sai (64 linhas), mas a classe do patch (`AccumuloVFSClassLoader`) é justamente a de `@PrepareForTest`: o PowerMock a reescreve (Javassist), o JaCoCo grava o ID (CRC64) dos bytes alterados e o `Analyzer` não casa com o `.class` original; **0 linhas do patch no ranking**. Sem correção simples. |
| **C. conflito de ASM depois de OOM** (hipótese 2) | FLINK-1705 | O passo 6 (`-Xmx6g`, disparado pelo `OutOfMemoryError` da 1ª repetição) rodava **sem** o ASM 9.1 do passo 5, e a análise final falhava com `IOException: Error while analyzing .../RegularPactTask.class` (ASM 3.x do projeto na frente do ASM 9 do JaCoCo): `jaguar2.xml` de 0 bytes. Com ASM 9.1 no bootclasspath a mesma classe analisa e o CSV sai. | **Passo 7**: depois do passo 6, se o log mostra conflito de ASM, repete com ASM 9.1 e o mesmo `-Xmx`. Na repetição desta sessão o passo 5 já resolveu (a máquina não estourou o heap); o passo 7 cobre o caminho antigo (testado só por inspeção do script e `bash -n`). CSV: 465 linhas, 17 no `InstanceConnectionInfo` (patch). |
| **D. falha no nível da classe** (hipótese 3) | ACCUMULO-1544 | O único erro é `MiniAccumuloClusterTest` (`@BeforeClass setupMiniCluster`: `Could not set master goal state, process returned 1`; o MiniAccumulo não sobe no contêiner e a referência do dataset tem o mesmo `E=1`). O JUnit chama `testFailure` com a descrição da **classe**, sem `testStarted`; o Jaguar 2 só enxerga falha por método (`<tests fail="0" pass="3">`, os 3 são de `MiniAccumuloConfigTest`). Não existe teste que falha nem janela de cobertura para ele. | **Nenhuma**: limitação do desenho do Jaguar 2 (ranking só com teste de método que falha). Fica `sem_saida` por natureza; no fork a matriz sai (3 linhas, todas `+`, sem linha `-`). |

## Tabela por bug (Jaguar 2 e fork depois da correção)
| bug | antes | Jaguar 2 agora | fork agora | passo que resolveu | situação |
|---|---|---|---|---|---|
| OAK-1789_07646fba | sem_saida | **ok** (463 linhas, 392 do patch) | matriz ok 14×714 | 9 (só Jaguar 2; o fork já saiu na 1ª tentativa) | válido |
| OAK-2047_a0a495f0 | sem_saida | **ok** (543, 259 do patch) | matriz ok 17×809 | 9 | válido |
| OAK-2047_ca63fdf3 | sem_saida | **ok** (540, 256 do patch) | matriz ok 17×806 | 9 | válido |
| FLINK-1705_5308ac83 | sem_saida (xml 0 B) | **ok** (465, 17 do patch) | matriz ok 562×22416 | 5 (e 7 para o caminho OOM) | válido |
| FLINK-2802_88a97768 | sem_saida | **ok** (272, 25 do patch) | matriz ok 296×7953 | 8 | válido |
| ACCUMULO-3383_97f16db4 | sem_saida | CSV ok (64 linhas) mas **sem linha do patch** | matriz ok 32×817 | 8 | formato válido, ranking não localiza a classe do patch (PowerMock) |
| ACCUMULO-1544_0cf2ff72 | sem_saida | **sem_saida** | matriz ok 3×457 (sem teste que falha) | — | inválido: falha só no `@BeforeClass` |

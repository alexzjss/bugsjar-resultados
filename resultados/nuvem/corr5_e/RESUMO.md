# corr5_e: resumo

Lote `lotes/corr5_e.txt` (17 bugs). Os dados ficam em `resultados/nuvem/corr5_e/` (Jaguar 1 + Jaguar 2; cópia `jaguar_c98/` para o validador),
`corr5_e_fork/` (fork; cópia `j2fork_c98/`) e `corr5_e_maven/` (Maven). O `rodar_lote_j2fork.sh` e o `rodar_lote.sh` pulam bugs que já têm `result.json`
na mesma pasta, por isso fork e Maven usaram `lotes/corr5_e_fork.txt` e `lotes/corr5_e_maven.txt` (cópias do lote). Validação por `validar_formatos.py`
(com as cópias `*_c98`): **os 17 bugs ficaram válidos em Maven, Jaguar 1, Jaguar 2 e fork.**

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| ACCUMULO-795_9453bcfa | ok | ok | ok | ok |
| FLINK-2658_ce68cbd9 | ok | ok | ok | ok |
| LOG4J2-147_17296089 | ok | ok | ok | ok |
| LOG4J2-378_ef8517e4 | ok | ok | ok | ok |
| LOG4J2-470_50340d0c | ok | ok | ok | ok |
| WICKET-128_7e1000dd | ok | ok | ok | ok |
| WICKET-1619_b154d12f | ok | ok | ok | ok |
| WICKET-16_3431e60d | ok | ok | ok | ok |
| WICKET-172_99e22ce4 | ok | ok | ok | ok |
| WICKET-2033_420ac965 | ok | ok | ok | ok |
| WICKET-2202_24ac1a35 | ok | ok | ok | ok |
| WICKET-2882_ebe56869 | ok | ok | ok | ok |
| WICKET-2961_3d8c9d75 | ok | ok | ok | ok |
| WICKET-3510_292a2582 | ok | ok | ok | ok |
| WICKET-3598_7c364566 | ok | ok | ok | ok |
| WICKET-5102_d110e307 | ok | ok | ok | ok |
| WICKET-5204_9e6efa61 | ok | ok | ok | ok |

## Causas e correções

Tudo em `ferramentas/nuvem/` (`ajustes_bug.sh`, `injetar_jaguar2.py`, `rodar_bug_jaguar.sh`, `rodar_bug*.sh`).

- **LOG4J2-147/378/470** (Jaguar 1 sem XML por timeout; Jaguar 2 sem CSV em 378/470): com uma JVM só o `LogManager` já foi inicializado por outros testes,
  então `SocketReconnectTest` (e `SocketMessageLossTest`) nunca conectam e esperam para sempre em `FutureTask.get()` (jstack em `SocketReconnectTest:70`).
  Correção: `JAGUAR_EXCLUI` (ajustes) exclui essas duas classes do Surefire na rodada Jaguar/fork (`--exclui` no injetor) e o `rodar_bug_jaguar.sh` apaga os
  `.class` correspondentes de `test-classes` antes do Jaguar 1, que os rodava mesmo fora da lista. **Código-fonte de teste intacto; no Maven puro as
  classes rodam normalmente** (a nota em `alteracoes.txt` aparece também no log do Maven, mas lá a exclusão não é aplicada). Esses 3 bugs não têm essas classes na matriz/CSV.
- **WICKET-128, 16, 172, 2882, 2961** (fork `sem_matriz`; 16/2882/2961 também sem CSV/XML): (a) repositório sem `pom.xml` na raiz (WICKET-128, 16, 172):
  `-pl wicket` falhava com "Could not find the selected project in the reactor"; `ajustes_bug.sh` cria um pom agregador mínimo na cópia de trabalho.
  (b) WICKET-2882/2961: `maven-compiler-plugin` 2.0.2 ignora `-Dmaven.compiler.executable`, então o fallback do javac 7 nunca valia (o javac 8 falha em
  `ValueMap.java:790`); o `ajustes_bug.sh` fixa o compiler-plugin 3.1 no pom raiz e os três `rodar_bug*.sh` agora disparam o fallback também com a mensagem
  "Compilation failure". (c) WICKET-16: arquivo de teste `NønÅsciiPäge.java` com nome não ASCII; locale POSIX → `cannot find symbol`; usa `LC_ALL=C.UTF-8` e
  `-Dsun.jnu.encoding=UTF-8`.
- **WICKET-1619, 2033, 2202** (fork `sem_matriz`): estavam sem matriz do fork por rodadas anteriores; rodaram agora sem mudança de script.
- **WICKET-3510, 3598, 5204** (Jaguar 2 `linha_com_8_campos`): um teste do wicket-datetime troca o `Locale` padrão da JVM única e o Jaguar 2 grava o score
  como `0,353553` (8 campos). `rodar_bug_jaguar.sh` normaliza o último campo para ponto; o arquivo original fica em `jaguar2/jaguar2.original_locale_virgula.txt`.
  Nenhum teste é alterado.
- **WICKET-5102** (Jaguar 1 `xml_sem_requirements`): `initializationError` por "The @Rule 'scope' must not be static": o JUnit 4.11 embutido no jar do Jaguar 1 vence o
  JUnit 4.10 do projeto. Agora o junit do projeto vai à frente no classpath do Jaguar 1 (`J1_JUNIT_PROJETO`). Também entraram os `target/test-classes` dos módulos irmãos
  no classpath do Jaguar 1 (o `build-classpath` não traz o test-jar de módulo do mesmo reactor).
- **ACCUMULO-795, FLINK-2658**: válidos sem mudança (as falhas anteriores eram da rodada antiga; corrigidas pelo `ACCUMULO_HOME` do Jaguar 1 e por rodadas posteriores).

## Alterações de teste
Nenhum código-fonte de teste foi editado. Mudanças só na cópia de trabalho e registradas em `alteracoes.txt` por bug: exclusão de 2 classes de teste do Surefire e remoção dos
`.class` delas em `test-classes` (LOG4J2-147/378/470, só nas rodadas Jaguar 1/2/fork), pom agregador na raiz e compiler-plugin 3.1 (wicket).

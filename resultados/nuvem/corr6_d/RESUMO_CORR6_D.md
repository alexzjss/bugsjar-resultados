# corr6_d: LOG4J2-410 (Jaguar 2 inválido, `csv_vazio`)

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| LOG4J2-410_8f0c4871 | ok (13 testes, 1 erro = SerializeTest, igual à referência) | **válido** (25 linhas no CSV; antes 0) | válido (90 requisitos, rodada junto) | válido (já era, `j2fork_g03`, não refeito) |

## Causas (duas) e correções (bloco `LOG4J2-410` em `ferramentas/nuvem/ajustes_bug.sh`)

1. **Duas execuções do Surefire no `log4j-slf4j-impl`** (`default-test` e `test-optional`, esta só com `OptionalTest`). Cada execução é uma JVM e o
   listener do Jaguar 2 grava `target/jaguar2.csv` no fim da JVM: a 2ª (OptionalTest, passa) sobrescrevia o CSV da 1ª. O XML mostrava `fail=0 pass=1`.
   Correção: `JAGUAR_EXCLUI=**/OptionalTest.java` na rodada Jaguar/fork (Maven puro continua com as duas execuções).
2. **O teste que falha não cobre nenhuma linha.** `SerializeTest.testLogger` falha em `oos.writeObject(logger)` (`NotSerializableException`, igual à referência) e cria
   o logger num inicializador de campo. No JUnit 4 a instância do teste é criada antes de `testStarted`, então o listener do Jaguar 2 zera a cobertura depois
   do único código do módulo que o teste executaria: 0 linhas, `csv_vazio` (`fail=1 pass=12` mas sem `<line>`). Testado também `runOrder=reversealphabetical` (SerializeTest
   em JVM limpa) e exclusão de `LoggerTest`: continuava vazio, e `LoggerTest` quebra depois do `SerializeTest` (NPE no `@Before`), por isso foram descartados.

## Alterou código de teste? **SIM** (só na cópia de trabalho, registrado em `alteracoes.txt` do bug)

`log4j-slf4j-impl/src/test/java/org/apache/logging/slf4j/SerializeTest.java`: as atribuições dos campos `logger` e `xlogger` foram movidas do inicializador de campo
para o início de `testLogger()`. O teste verifica o mesmo e falha com a mesma exceção/linha (confirmado: 13 testes, 1 erro, o mesmo teste da referência). Efeito: o
`getLogger` passa a ser coberto pelo teste que falha. Sem essa alteração o CSV do Jaguar 2 é vazio por construção. A mudança vale para as rodadas Maven/Jaguar/fork que
passarem por `ajustes_bug.sh`; os resultados do fork já existentes (`j2fork_g03`) foram feitos sem ela e continuam válidos.

Saída: `resultados/nuvem/corr6_d/` (Jaguar 2 + Jaguar 1).

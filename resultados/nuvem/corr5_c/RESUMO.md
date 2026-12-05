# corr5_c: Jaguar 2 com `csv_vazio` (log4j2, flink, accumulo)

Branch `corr5-corr5_c`. Saídas: `resultados/nuvem/corr5_c/` (Jaguar 1 + Jaguar 2), `resultados/nuvem/corr5_c_fork/` (matriz do fork) e
`resultados/nuvem/corr5_c_maven/` (Maven). Três pastas porque o `result.json` de uma ferramenta fazia as outras serem puladas (retomável).
Validação: `validar_formatos.py` (agora também lê `corr5_?` e `corr5_?_fork`).

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| ACCUMULO-1544 | ok | **inválido** (csv_vazio) | ok | ok |
| ACCUMULO-3077 | ok (corrigido) | ok (28 linhas, corrigido) | ok | ok |
| FLINK-2484 | ok | ok (174) | ok | ok |
| FLINK-2734 | ok | ok (7) | ok | ok |
| LOG4J2-104 | ok | **inválido** (csv_vazio) | ok | ok |
| LOG4J2-1058 | ok | ok (19, corrigido) | ok | ok |
| LOG4J2-1061 | ok | ok (14, corrigido) | ok | ok |
| LOG4J2-1402 | ok | ok (4525) | ok | ok (matriz do `j2fork_c01`; nesta rodada estourou o timeout de 2 h) |
| LOG4J2-410 | ok | **inválido** (csv_vazio) | ok | ok |
| LOG4J2-56 | ok | **inválido** (csv_vazio) | ok | ok |
| LOG4J2-793 | ok | **inválido** (csv_vazio) | ok | ok |

## Correções (em `ferramentas/nuvem/`)
1. **Várias execuções do Surefire** (LOG4J2-1058, 1061, FLINK-2484/2734 conforme o módulo): cada execução (`default-tests`, `test-optional`) é uma JVM e o
   listener grava `target/jaguar2.csv` no fim dela; a última sobrescrevia a do teste que falha (`pass=1 fail=0`, csv vazio). Passo 10 do
   `rodar_bug_jaguar.sh`: `execucoes_falhas.py` acha as execuções com teste que falha/erro no log e `injetar_jaguar2.py --exec-so=ID` põe `skip=true` nas outras.
   Os testes das execuções puladas não rodam na tentativa final (registrado em `alteracoes.txt`; o código de teste não é alterado).
2. **ACCUMULO-3077**: (a) Maven falhava em `accumulo-test` (dependência `accumulo-native:tar.gz:1.7.0-SNAPSHOT`, só existe na fase package; a referência do dataset falhava igual),
   então os testes do módulo `test` (onde estão os testes que falham) nunca rodavam: `ajustes_bug.sh` remove só essa `<dependency>` do `test/pom.xml` (testes e código intactos).
   (b) o patch está em `server/base` e `server/tserver`, o teste que falha em `test`: `jaguar2.classesDirs` passou a listar as classes de todos os módulos (separador `:`) quando há vários módulos.
   Efeito colateral positivo no Maven (3077 era `falha_build`, agora `ok`).

## Inválidos que não têm correção (causa estrutural do Jaguar 2, sem alterar a ferramenta)
O Jaguar 2 zera a cobertura em `testStarted` e só lista linhas cobertas **pelo corpo** do teste que falha, em blocos que terminam sem exceção (o JaCoCo marca o probe no fim do bloco).
- **LOG4J2-104**: falha em `ClassCastException` no construtor do teste (`LogManager.getLogger` em `<init>`; o patch está no inicializador estático de `LogManager`), antes de `testStarted`.
- **LOG4J2-410**: o logger é criado no inicializador de campo do teste; o corpo só chama `ObjectOutputStream.writeObject` (JDK) e falha com `NotSerializableException`.
- **LOG4J2-56**: `LevelTest.testDefault` chama `Level.valueOf` (sintético do enum, sem linha de código do módulo).
- **LOG4J2-793**: `ClassCastException` dentro de `Log4jLogger.debug(Marker,...)` logo no 1º bloco: nenhuma linha fica com probe marcado.
- **ACCUMULO-1544**: falha de classe em `@BeforeClass` (`Could not set master goal state`); sem `testStarted` do método, o listener não registra a falha. Só converter `@BeforeClass` em `@Before` (alteração de código de teste) mudaria isso; não foi feito.
Nesses cinco, o fork (matriz de cobertura, Jaguar 2 c3nt4ur1) e o Jaguar 1 são válidos.

Nenhuma correção alterou código de teste dos bugs; as alterações de build estão em `alteracoes.txt` de cada bug.

# FLINK-1496 (jaguar_w07): Jaguar 2 sem_saida

Maven: ok (535 testes, 1 falha em BufferReaderTest, 0 erros). Jaguar 1: ok.

Tentativas registradas em tentativas.txt:
- 1: mvn 3.9 + javac 8 + Jaguar 2 (pipeline padrão): sem_saida.
- 4: mvn + Surefire 2.22.2 forçado (retentativa já prevista no rodar_bug_jaguar.sh): sem_saida.

Causa observada (maven_surefire_projeto.log.gz): durante o `testRunFinished` do listener JaguarJUnitRunListener,
`JaCoCoController.analyze` lança `RuntimeException: Error while analyzing .../flink-runtime/target/classes/
org/apache/flink/runtime/operators/RegularPactTask.class`, causado por `NullPointerException` em
`org.jacoco.core.internal.analysis.InstructionsBuilder.addProbe` (JaCoCo 0.8.7). Ou seja: as probes do jacoco.exec
não batem com a classe analisada, e o Jaguar 2 não grava jaguar2.csv.

Não foi feita uma correção própria: a causa está no injetor/agente JaCoCo, e o briefing proíbe alterar o injetor
da main. Um ajuste só de limite de tempo ou de comando não atacaria essa exceção. Para resolver, seria preciso
investigar a classe RegularPactTask (compilação, versão de bytecode) ou trocar o agente.

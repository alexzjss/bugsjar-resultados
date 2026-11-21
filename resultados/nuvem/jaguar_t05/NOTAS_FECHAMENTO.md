# jaguar_t05: notas do fechamento (21/11/2026, ~14:52 UTC)

Bugs sem result.json (sem resultado final):
- bugs-dot-jar_ACCUMULO-633_8dad5e0f (core): iniciado 13:37 UTC. Os processos do rodar_bug_jaguar.sh
  estavam ativos às 14:28 UTC e não existiam mais às 14:51 UTC, sem result.json nem linha no resultados.csv.
  Causa não identificada. Não rerrodado: 2 h de limite não cabem antes do prazo de 15:00 UTC.
- bugs-dot-jar_LOG4J2-430_238ce8aa (log4j-core): mesmo caso. O maven.log.gz parcial mostra erro de
  ServerSocket no SimpleSmtpServer (dumbster), possivelmente porta ocupada.

Bugs com resultado final:
- LOG4J2-147: timeout no Maven (2 h). Travou em SocketReconnectTest (teste 43 de 112). Jaguar 1: sem_saida_rc1
  (NoClassDefFoundError javax/jms/MessageListener). Não rerrodado pelo prazo.
- ACCUMULO-217 e ACCUMULO-209: Maven ok; Jaguar 2 ok; Jaguar 1 em timeout de 2 h (ainda processando).

Nenhuma correção de código foi feita nesta frente. Nenhum resultado foi inventado.

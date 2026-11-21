# jaguar_s09: notas da conferência final

- Lote concluído às 05:29 UTC (02:29 Brasília), 6/6 bugs com result.json. RESUMO.md gerado pelo runner.
- LOG4J2-260 (logging-log4j2): NÃO deu ok. Não foi feita nova tentativa: o script já fez as 2 tentativas
  registradas em `tentativas.txt` (limite por bug).
  - Maven (Jaguar 2): timeout de 3600 s na fase de testes (`maven.log.gz`: testes de socket/SMTP travados, "Session
    terminated, killing shell... killed"). O `dependency:build-classpath` do módulo `core` nunca rodou, por isso
    `core/target/jaguar-cp.txt` não foi gravado.
  - Jaguar 1: `NoClassDefFoundError: org/easymock/IAnswer` (`jaguar1/jaguar1_1.log.gz`). Consequência do passo anterior:
    `jaguar1/classpath1.txt` não contém easymock.
  - Causa classificada como do bug/ambiente de testes (testes que travam), não de correção do injetor. Não alterei nada.
- Demais 5 bugs: ok no Maven e no Jaguar 1. FLINK-3740 com jaguar2=sem_saida (esperado, ver instruções da rodada).

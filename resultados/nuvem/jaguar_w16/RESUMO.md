# jaguar_w16 (rodada 4): resumo

**Resultado: 0 de 8 bugs com dados completos.** Os 8 são `logging-log4j2` / `log4j-core` e todos ficaram bloqueados.
Estado por ferramenta (todos os 8 bugs): Maven `timeout`, Jaguar 2 `timeout`, Jaguar 1 `sem_saida_rc1`.

## Causa do bloqueio

1. **SMTPAppenderTest trava o Surefire.** O teste sobe um servidor dumbster em `PORTNUM` (log4j-core). A porta já
   está ocupada no container (`java.net.BindException: Address already in use`). Sem servidor, o `SMTPAppender` fica
   esperando o envio para sempre, sem timeout (thread dump confirmado: `SMTPManager.sendMultipartMessage`).
2. **Por isso o Maven não termina.** Com o timeout de 900 s por bug, o `mvn` é cortado no meio da suíte. Os testes
   contados (189 a 193 por bug, 9 a 10 falhas, 19 erros) são só os executados até o corte, não a suíte completa.
3. **Jaguar 1 sem classpath de teste.** O `dependency:build-classpath` roda depois do `mvn test`, então não é
   gerado quando o `mvn` é cortado. O Jaguar 1 sobe sem o easymock e falha com `ClassNotFoundException:
   org.easymock.IAnswer` (`jaguar1/jaguar1_1.log.gz`).

## Tentativas

| # | configuração | resultado |
|---|---|---|
| 1 | 3 workers, timeout 3600 s | 430, 447 e 464 presos no SMTP ao mesmo tempo. Parado após ~30 min. |
| 2 | 1 worker, timeout 3600 s | 430 preso no mesmo ponto (`Address already in use`). Parado após ~30 min. |
| 3 | 1 worker, timeout 900 s por bug (`TIMEOUT_S=900 J1_TIMEOUT_S=900`) | Lote completo: 8 bugs com timeout no Maven, Jaguar 2 e Jaguar 1 falhos. |

Evidências das tentativas 1 e 2 em `_bloqueio_smtp/`.

## Bugs bloqueados pelo log4j-core

Todos os 8 pelo mesmo motivo (item 1 acima): LOG4J2-430_238ce8aa, 447_0343e9c7, 464_484c865f, 466_7b9e48e8,
470_50340d0c, 478_11763dee, 492_24a3bed4, 492_61ccbb95.

## Ajustes locais

- Não alterei o injetor, o pom de teste, a `main` nem o `rodar_bug_jaguar.sh`.
- Mudança operacional: timeout de 900 s por bug (variável de ambiente, não código) para cada bug terminar com log e
  resultado em vez de travar 1 hora.
- Não excluí `SMTPAppenderTest`. Excluir exige mudar o pom injetado (Surefire 2.16 não aceita `-Dtest` com `!`).
  Decisão para outra rodada, conforme instrução da sessão que coordena esta frente.

## Próximo passo sugerido

Resolver o `SMTPAppenderTest` (porta livre ou exclusão de classe no pom injetado, marcada no resultado) e reexecutar
os 8 bugs com timeout de 3600 s. Também vale rodar o `dependency:build-classpath` antes do `mvn test`, para o
Jaguar 1 não depender do Maven terminar.

`resultados.csv` lista o estado de cada bug. Os lotes são retomáveis: o runner pula bugs com `result.json`.

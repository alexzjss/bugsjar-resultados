# jaguar_w16 (rodada 4): resumo

**Status: lote NÃO concluído. Nenhum dos 8 bugs gerou resultado (maven, Jaguar 2 e Jaguar 1: todos não concluídos).**

## Bloqueio

Todos os 8 bugs são do `logging-log4j2`, módulo `log4j-core` (Surefire 2.16 do projeto). O bug 430 trava
no `SMTPAppenderTest`:

- `SimpleSmtpServer.start(PORTNUM)` falha com `java.net.BindException: Address already in use` (a porta do
  teste já está ocupada no container);
- sem servidor, o `SMTPAppender` fica preso em `SMTPManager.sendMultipartMessage` (thread dump confirmado),
  sem timeout. Cada tentativa ficaria 1 hora presa no `TIMEOUT_S`, então o lote inteiro levaria horas
  sem produzir dados.

## Tentativas

| # | configuração | resultado |
|---|---|---|
| 1 | 3 workers (`rodar_lote_jaguar.sh jaguar_w16 3`) | 430, 447 e 464 presos no SMTP ao mesmo tempo, ~30 min sem concluir. Parado manualmente. Hipótese inicial: porta compartilhada entre workers. |
| 2 | 1 worker (`rodar_lote_jaguar.sh jaguar_w16 1`) | 430 preso no mesmo ponto (`Address already in use`), então a colisão entre workers não era a única causa. Parado manualmente após ~30 min. |

Evidências em `_bloqueio_smtp/` (`maven_430.log.gz` das duas tentativas, `injecao.jsonl` e `tentativas.txt`).

## Ajustes locais não feitos

- Não alterei o injetor, o pom de teste nem o `rodar_bug_jaguar.sh`.
- A única exclusão confiável do `SMTPAppenderTest` exige mudar o pom injetado (Surefire 2.16 não aceita `-Dtest` com `!`).
  Isso fica como próxima decisão, não foi aplicado nesta rodada.

## Próximos passos possíveis

1. Excluir `SMTPAppenderTest` só no módulo `log4j-core` do pom injetado e reexecutar os 8 bugs (muda o escopo
   de testes em relação à referência, precisa ser marcado no resultado).
2. Rodar em um ambiente com a porta do dumbster livre e com timeout de teste por classe.
3. Retomar a rodada desta frente com outros bugs enquanto o log4j-core fica de fora.

`resultados.csv` lista o estado de cada bug. Os lotes são retomáveis: o runner pula bugs com `result.json`.

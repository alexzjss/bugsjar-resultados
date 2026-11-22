# jaguar_k12: bugs sem resultado completo

## bugs-dot-jar_MATH-631_334c01e6 (commons-math): não concluído
- Maven puro e Maven com Jaguar 2 chegaram a rodar em todas as tentativas. O Jaguar 1 foi interrompido em todas.
- Três tentativas (22:55, 23:27 e 00:00 UTC), todas encerradas pelo ambiente: log do ambiente com
  `Received signal, shutting down gracefully` (terminated) e `Claude Code stopped due to context cancellation`.
  Nenhuma tentativa chegou ao `result.json`.
- Saída parcial da última tentativa: `interrompidos/MATH-631_tentativa3_saida_parcial.tar.gz`.
  As saídas das tentativas anteriores foram apagadas (estavam só em /tmp durante a retomada).
- Registrado como falha definitiva: ambiente, não o bug. Não entra na tabela de resultados.

## bugs-dot-jar_WICKET-1897_8ee095bf (wicket): falha_build / falha_build / sem_classes
- Causa (script/metodologia, não ambiente): o injetor do Jaguar 2 troca o JUnit 3.8.1 do projeto por 4.12.
  O código de produção do wicket usa `junit.framework`, que não existe no 4.12, e a compilação falha.
  O Maven puro compila (referência da rodada). Não foi alterado o injetor, porque a mudança afetaria todas as frentes.
- Pode afetar as outras frentes com wicket (j07 tem 13 bugs). Vale verificar antes da consolidação.

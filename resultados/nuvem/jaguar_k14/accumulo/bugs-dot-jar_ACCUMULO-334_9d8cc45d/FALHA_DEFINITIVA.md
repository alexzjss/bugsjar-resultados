# ACCUMULO-334 (accumulo, módulo src/core): falha definitiva do Jaguar 1 (frente jaguar_k14)

Status registrado: Maven `ok` (273 testes, 2 falhas, 1 erro: o Maven puro do dataset tem o mesmo resultado),
Jaguar 2 com saída gravada (`jaguar2/jaguar2.csv`, `jaguar2.xml`), **Jaguar 1 sem XML (`control-flow-1.xml` não gerado)**.
Não há `result.json` para este bug: o worker morreu antes de consolidar.

## Tentativas (3 execuções, mesma sequência de testes)
1. ~22:57 UTC (lote original): worker morreu durante o Jaguar 1, sem result.json.
2. ~23:28 UTC (relançamento após remover `.claim` órfão): Maven OK; Jaguar 1 parou no mesmo ponto; worker morreu.
3. ~00:01 UTC (`setsid`, lote com 1 worker): Maven OK; Jaguar 1 parou no mesmo ponto (teste #61); worker e lote morreram.

## Causa observada (as três tentativas)
- Último teste concluído: `IntersectingIteratorTest.test4` (teste #61 de 54 classes em `testes1.txt`, contagem de `Test # N`).
- Logo depois, a thread `org.apache.accumulo.start.classloader.AccumuloFilesystemAlterationMonitor` lança
  `java.lang.NullPointerException` em `org.apache.commons.jci.monitor.FilesystemAlterationObserverImpl$MonitorFileImpl.listFiles`
  (ver `jaguar1/jaguar1_1.log.gz`, fim do arquivo).
- Depois disso, o processo do Jaguar 1 e o worker bash deixam de existir sem gravar `control-flow-1.xml` nem `result.json`.
  Não foi possível confirmar a origem do kill; o log do gerenciador do ambiente mostra sinais `terminated` do processo do
  Claude Code em 23:01 e 23:34 UTC, mas não coincide com as três mortes.
- Como o ponto de parada é o mesmo nas três execuções, não parece ser ruído de ambiente. Não foi investigada a causa interna
  (provável interação entre o monitor de classloader do Accumulo e os diretórios que os testes criam e apagam).

## Arquivos
- `maven.log.gz`, `surefire-reports.tar.gz`, `tests.tsv`: Maven completo da tentativa 3.
- `jaguar2/`: saída completa do Jaguar 2 da tentativa 3.
- `jaguar1/jaguar1_1.log.gz`: log completo do Jaguar 1 da tentativa 3 (termina na NullPointerException).
- `jaguar1/testes1.txt`, `classpath1.txt`, `comando1.txt`: entradas do Jaguar 1.

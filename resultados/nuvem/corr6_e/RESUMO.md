# corr6_e: LOG4J2-56 (Jaguar 2)

Saída: `resultados/nuvem/jaguar_corr6_e/`.

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| logging-log4j2 `bugs-dot-jar_LOG4J2-56_3eb44094` | ok (18 testes, 1 erro = referência) | **válido** (12 linhas; antes csv_vazio) | válido (405) | válido (18 x 1422), inalterado |

## Causa
O teste que falha, `LevelTest.testDefault`, termina por exceção (`Level.valueOf` lança `IllegalArgumentException`).
O JaCoCo só grava probe na saída normal do método (return/athrow); uma exceção vinda de método chamado não marca nada.
Na suíte completa o enum `Level` já foi inicializado por testes anteriores (JVM única), e o Jaguar 2 zera a cobertura a cada teste.
Resultado: o teste que falha não cobre nenhuma linha e o `jaguar2.csv` sai vazio. A matriz do fork confirma: a linha do teste que falha tem 0 colunas cobertas.
Reproduzido isoladamente com JaCoCo 0.8.7 e 0.8.13 (mesmo resultado; só o `<clinit>` do enum, linhas 35–73, é cobrível).

## Correção (`ferramentas/nuvem/`)
- `ajustes_bug.sh`: bloco isolado `*LOG4J2-56_*` que exporta `J2_SO_FALHANDO=1`.
- `rodar_bug_jaguar.sh`, passo 10 (só age com `J2_SO_FALHANDO` e Jaguar 2 vazio): repete o Maven+Jaguar 2 só com os métodos que falham
  (`-Dtest=LevelTest#testDefault`, JVM nova), de modo que o teste que falha inicializa o enum. Com a classe inteira a ordem dos métodos varia
  (testGoodLevels pode inicializar antes e o CSV volta vazio), por isso o filtro é por método. Três execuções seguidas deram 12 linhas.
- `jaguar2.csv/xml/jacoco.exec` vêm da repetição; `maven.log.gz`, `tests.tsv` e `surefire-reports.tar.gz` são da suíte completa (Maven inalterado);
  a repetição fica em `maven_so_falhando.log.gz`; `tentativas.txt` registra o passo 10.

## Limitação
O CSV lista só as linhas do `<clinit>` do enum `Level` (35–73), não `Level.toLevel` (linhas do patch, 96–101): o JaCoCo não consegue cobri-las
num teste que sai por exceção. O ranking tem 1 teste (o que falha) e nenhum que passa, então todo score é 1.0.

Nenhum código de teste foi alterado. O código do bug também não.

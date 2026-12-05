# corr6_c: Jaguar 2 LOG4J2-104 (módulo api)

Saída completa em `resultados/nuvem/jaguar_corr6_c/logging-log4j2/bugs-dot-jar_LOG4J2-104_3b12e13d/`.

| bug | Maven | Jaguar 2 | Jaguar 1 | fork (matriz) |
|---|---|---|---|---|
| LOG4J2-104_3b12e13d | ok (45 testes, 21 erros = referência) | **válido** (189 itens no CSV; antes `csv_vazio`) | válido (inalterado) | válido (inalterado, 45 x 1759) |

## Causa
Os 21 testes falham no **construtor** da classe de teste (`TestLogger logger = (TestLogger) LogManager.getLogger(..)` -> `ClassCastException`,
igual à referência; o patch troca `log4j-provider.xml` por `.properties`). O JUnit 4 executa o construtor **antes** de `fireTestStarted`, e o
`JaguarJUnitRunListener` zera a cobertura em `testStarted`. As linhas do `LogManager` ficavam fora de todo teste que falha e o CSV saía vazio.

## Correção
- `ferramentas/jaguar2/extra_log4j2_104/` (fonte + `jaguar2-semreset.jar`): `saeg.JaguarSemResetListener` não zera no `testStarted`, só depois de gravar o teste (`testFinished`).
- `injetar_jaguar2.py`: novas variáveis `JAGUAR_LISTENER` (classe) e `JAGUAR_LISTENER_CP` (jar em `additionalClasspathElements`); sem elas nada muda.
- `ajustes_bug.sh`: bloco `*LOG4J2-104_*` define as duas variáveis.

Código de teste e código do bug **não foram alterados**. Maven e Jaguar 1 não usam o listener. Resultado: `LogManager` linhas 91-94 etc. com cef=20 (20 dos 21 testes que falham).

Observação: `rodar_lote_jaguar.sh LOTE` grava em `resultados/nuvem/LOTE/`; a pasta foi renomeada para `jaguar_corr6_c` para o `validar_formatos.py` (que só varre `jaguar_*` e `j2fork_*`) enxergá-la.

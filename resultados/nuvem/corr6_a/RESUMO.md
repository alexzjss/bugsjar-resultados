# corr6_a: Jaguar 2 do ACCUMULO-1544 (1 bug)

Resultado: **Jaguar 2 passou a ser válido** (228 linhas em `jaguar2.csv`, inclui a linha 340 de `MiniAccumuloCluster`, onde está o patch).
Saída válida: `resultados/nuvem/jaguar_corr6_a/` (Jaguar 2 e Jaguar 1 do bug; a primeira tentativa, ainda com o listener original e `jaguar2.csv` vazio, ficou em `resultados/nuvem/corr6_a/`).

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| ACCUMULO-1544_0cf2ff72 | ok | **válido** (antes csv_vazio) | válido | válido (inalterado, `j2fork_c96`) |

## Causa
O teste que falha, `MiniAccumuloClusterTest`, falha no `@BeforeClass` (`setupMiniCluster`): o `MiniAccumuloCluster.start()` executa o `Initialize`
com `--username root` (o patch remove esse argumento) e o processo filho responde `Unknown option: --username`, depois
`Could not set master goal state, process returned 1`. A falha é igual na referência do dataset (`ref_tests_run_final` = 4 testes, 1 erro).
Falha de classe chega ao JUnit como `testFailure` sem `testStarted`/`testFinished`; o `JaguarJUnitRunListener` 0.0.2 só marca `fail=true` e
nunca salva a cobertura, então nenhum teste que falha tem cobertura e o `jaguar2.csv` sai vazio (os outros 3 testes passam e o Jaguar 2 só lista linhas de testes que falham).

## Correção
- `ferramentas/jaguar2/classfail/` (fonte + jar): `ClassFailJaguarListener` estende `JaguarJUnitRunListener` sem mudar o algoritmo: zera a cobertura em `testRunStarted`
  (começo da classe) e, se `testFailure` ocorre fora de um teste, chama `jaguar.testFinished(true)` (a classe conta como teste que falhou, com a cobertura do `@BeforeClass`).
- `injetar_jaguar2.py`: com `JAGUAR2_CLASSFAIL_JAR` definida (e sem `--helper`, ou seja, não afeta o fork) usa esse listener e põe o jar em `additionalClasspathElements` do Surefire.
- `ajustes_bug.sh`: bloco `case *ACCUMULO-1544_*` define `JAGUAR2_CLASSFAIL_JAR`. Só esse bug; os demais ficam como estavam.

## Alterou código de teste?
Não. Nem teste nem produção; só a configuração injetada no `pom.xml` da cópia de trabalho (diff em `jaguar2/pom.diff`, registro em `alteracoes.txt`).

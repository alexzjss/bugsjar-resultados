# Lote jaguar_w02 (rodada 4): resumo

Projeto accumulo, módulo `src/core`, 8 bugs. Ambiente: 4 vCPU, 15 GB, JDK 8, Maven 3.9.11 (builder), Jaguar 2 0.0.2, Jaguar 1 (Tarantula).

## Estado por bug

| bug | maven | jaguar2 | jaguar1 (tentativa 1) | jaguar1 (final) | testes | falhas | erros | ref reproduzida | Jaguar 2 linhas CSV |
|---|---|---|---|---|--:|--:|--:|---|--:|
| bugs-dot-jar_ACCUMULO-189_6dbbdc21 | ok | ok | timeout (3600 s) | ok | 266 | 1 | 1 | sim | 425 |
| bugs-dot-jar_ACCUMULO-189_cd7feb4d | ok | ok | timeout (3600 s) | ok | 279 | 1 | 1 | sim | 425 |
| bugs-dot-jar_ACCUMULO-193_8ad5a888 | ok | ok | timeout (3600 s) | ok | 278 | 1 | 1 | sim | 165 |
| bugs-dot-jar_ACCUMULO-193_c831e44d | ok | ok | timeout (3600 s) | ok | 265 | 1 | 1 | sim | 165 |
| bugs-dot-jar_ACCUMULO-209_397f86f6 | ok | ok | timeout (3600 s) | ok | 279 | 2 | 0 | não | 439 |
| bugs-dot-jar_ACCUMULO-209_76d727f0 | ok | ok | timeout (3600 s) | ok | 266 | 2 | 0 | não | 439 |
| bugs-dot-jar_ACCUMULO-217_46f62443 | ok | ok | timeout (3600 s) | ok | 270 | 1 | 1 | sim | 196 |
| bugs-dot-jar_ACCUMULO-217_add180fb | ok | ok | timeout (3600 s) | ok | 285 | 1 | 1 | sim | 194 |

## Detalhe da falha da tentativa 1 do Jaguar 1

Em todos os 8 bugs o Jaguar 1 passou do último teste da lista (o log mostra o último `Passed`) e não produziu `control-flow-1.xml` até o timeout de 3600 s. O log de um dos bugs tem um NPE na thread `AccumuloFilesystemAlterationMonitor` (`org.apache.commons.jci`), que pode manter a JVM viva. Um jstack não foi possível (a JVM não respondeu ao attach). O teste isolado de ACCUMULO-189 rodou em 30 s e gerou o XML (`teste_jaguar_w02/`), então o travamento não é determinístico.

Tentativa 2 (mesmo `rodar_bug_jaguar.sh`, sem mudar código, `J1_TIMEOUT_S=1200`): Jaguar 1 `ok` nos 8 bugs, em 31 a 35 s cada. Os arquivos da tentativa 1 ficaram em `<bug>/tentativa1_j1_timeout/`.

## Observações

- As linhas `timeout` do `resultados.csv` são da tentativa 1; as linhas `ok` depois delas são da tentativa 2.
- `falhas`/`erros`: contagens do Surefire com o agente do JaCoCo e uma JVM só (ver CLAUDE.md). Os testes falhando na comparação com a referência estão em `result.json` (`testes_falhando`, `ref_testes_falhando`).
- Não houve correção no injetor nem no `rodar_bug_jaguar.sh`.
- Não foi rodado o `estado_bugs.py`; a consolidação geral fica para depois.
- Durante a rodada enviei por engano um SIGQUIT (thread dump) a um processo de outro bug (ACCUMULO-217); o JVM continua e o log de Maven desse bug registra o dump.

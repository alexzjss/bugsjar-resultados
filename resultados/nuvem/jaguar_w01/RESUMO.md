# jaguar_w01: rodada 4 (8 bugs ACCUMULO), Maven + Jaguar 2 + Jaguar 1

Branch `jaguar-w01`. Pipeline: `ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_w01 3`, JDK 8, 4 vCPUs, 15 GB.

## Estado final (última tentativa de cada bug)

| bug | módulo | maven | jaguar2 | jaguar1 | testes | falhas | linhas J2 | tentativa |
|---|---|---|---|---|---|---|---|---|
| ACCUMULO-151_b007b22e | (raiz) | ok | ok | timeout (3 h) | 272 | 2 | 334 | 1 + 2 (J1 3 h) |
| ACCUMULO-178_2f0643a9 | (raiz) | ok | ok | timeout (3 h) | 259 | 4 | 1691 | 1 + 2 (J1 3 h) |
| ACCUMULO-178_efef09b0 | (raiz) | ok | ok | timeout (3 h) | 272 | 4 | 1702 | 1 + 2 (J1 3 h) |
| ACCUMULO-1544_0cf2ff72 | minicluster | ok | sem_saida | ok | 4 | 0 | 0 | 1 + ASM 1ª (ok) + ASM 2ª (sem_saida) |
| ACCUMULO-1730_872b6db3 | core | ok | sem_saida | ok | 510 | 4 | 0 | 1 + ASM 1ª (sortpom) + ASM 2ª (sem_saida) |
| ACCUMULO-1732_941e3cb1 | core | ok | sem_saida | ok | 510 | 0 | 0 | 1 + ASM 1ª (sortpom) + ASM 2ª (sem_saida) |
| ACCUMULO-1800_3143b9c5 | proxy | ok | sem_saida | ok | 33 | 1 | 0 | 1 + ASM 1ª (sortpom) + ASM 2ª (sem_saida) |
| ACCUMULO-1800_8ec4cb84 | proxy | ok | sem_saida | ok | 34 | 0 | 0 | 1 + ASM 1ª (sortpom) + ASM 2ª (sem_saida) |

Resumo: Maven ok em 8/8. Jaguar 1 ok em 5/8 (1544, 1730, 1732, 1800 ×2); timeout em 3/8 (151, 178 ×2), mesmo com 3 h.
Jaguar 2 gerou saída em 3/8 (151, 178 ×2); sem_saida em 5/8 (1544, 1730, 1732, 1800 ×2).

## Diagnóstico

- **Jaguar 2 sem_saida.** O classpath de teste traz `asm:asm:3.1` (ASM 3, onde `ClassVisitor` é interface)
  antes de `org.ow2.asm:asm:9.1`, que o JaCoCo 0.8.7 usa. O log mostra
  `ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class`, e o listener não grava o CSV.
  No 1544 (minicluster) a JVM do Surefire também cai no fim do teste (`forked VM terminated`).
- **Ajuste de ASM (`ajuste_asm_pom.py`, `AJUSTE_ASM=1`).** Acrescenta `org.ow2.asm:asm:9.1` (test) ao POM do módulo.
  Problemas em 2 rodadas: (1) a primeira versão inseriu fora da ordem do sortpom (`falha_build` em 20 s);
  (2) a versão corrigida ordena por escopo/groupId/artifactId, mas não basta: a dependência direta é declarada
  depois do `asm-3.1` transitivo e o Maven põe a ordem de declaração no classpath. O erro persiste no 1544 e nos
  outros 4 bugs ficaram `sem_saida`. **O ajuste não resolveu.**
- **Jaguar 1 timeout** (151, 178 ×2). Mesmo com 3 h (`J1_TIMEOUT_S=10800`) não terminou. Não investigado a fundo.

## Próximo passo sugerido

- Jaguar 2: testar `classpathDependencyExcludes` do Surefire (excluir `asm:asm`) ou `<exclusions>` no módulo, não só
  acrescentar a dependência; decidir se os testes de ASM 3 podem ser excluídos.
- Jaguar 1: inspecionar `jaguar1/jaguar1_*.log.gz` de 151 e 178 para ver onde trava.

## Onde estão as tentativas anteriores

`_tentativa1/` (rodada inicial: Jaguar 2 sem_saida em 5 bugs, Jaguar 1 timeout em 3, 1h),
`_tentativa2/` (ASM 1ª versão: sortpom), `_tentativa3/` (ASM 2ª: sem_saida). CSV de cada uma em `*/tentativas_csv/`.
Pastas de cada bug em `accumulo/<bug>/` são a última tentativa. `tentativas.txt` lista as etapas de cada uma.
Para cada bug: `result.json`, `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`, `jaguar2/`, `jaguar1/`.

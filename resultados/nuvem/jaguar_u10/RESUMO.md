# Lote jaguar_u10: resumo (Jaguar 2 + Jaguar 1, frente de diagnóstico do sem_saida)

Branch: `jaguar-u10`. Início do lote: 2026-11-21 11:45 UTC; fim: 12:00 UTC (0,25 h de relógio, 8 bugs, 3 workers).

## Resultado por bug

| projeto | bug | módulo | maven | jaguar2 | jaguar1 | segundos |
|---|---|---|---|---|---|--:|
| accumulo | ACCUMULO-3945_36225565 | shell | ok | ok | ok | 39 |
| logging-log4j2 | LOG4J2-104_3b12e13d | api | ok | **sem_saida** | ok | 38 |
| jackrabbit-oak | OAK-1668_63070cf9 | oak-lucene | ok | ok | ok | 136 |
| accumulo | ACCUMULO-4138_4d23d784 | core | ok | ok | ok | 256 |
| logging-log4j2 | LOG4J2-1310_c6318b63 | log4j-core | ok | ok | ok | 629 |
| jackrabbit-oak | OAK-2250_08b25cb0 | oak-lucene | ok | ok | ok | 286 |
| jackrabbit-oak | OAK-3156_786b3d76 | oak-lucene | ok | ok | ok | 143 |
| jackrabbit-oak | OAK-2524_977a31d8 | oak-lucene | ok | ok | ok | 896 |

Contagem por status (8 bugs): maven ok 8; jaguar2 ok 7, sem_saida 1; jaguar1 ok 8.

Obs.: o `RESUMO.md` automático do lote contou 10 bugs porque o `_diagnostico/` (duas tentativas antigas do ACCUMULO-3945)
tem `result.json` em um nível a mais. Os números acima são os da lista de 8 bugs.

## Diagnóstico do sem_saida

Causa 1 (ACCUMULO-3945 shell; corrigida). O classpath de teste do módulo traz `asm:asm 3.1` (ASM antigo, em que
`ClassVisitor` é interface). O `jaguar2-jacoco-provider` puxa o `org.jacoco.core 0.8.7`, que precisa do ASM 9.x. Ao
gravar o jaguar2 no fim dos testes, a JVM do Surefire morre com
`class org.jacoco.core.internal.flow.ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class`
(`There was an error in the forked process`). O listener não grava o csv, e o `tem_relatorio && !tem_j2` vira sem_saida.
Os relatórios do Surefire existem porque os testes rodaram antes da queda.

Correções testadas (no `injetar_jaguar2.py` e no `rodar_bug_jaguar.sh` desta branch; não mexi na `main`):
1. Tentativa 1 (sem commit, só o diagnóstico com a configuração de origin/main): o erro reproduziu.
2. Tentativa 2 (commit `e60986ed1`): ASM 9.1 como dependência direta de teste. Não bastou: o `asm:asm 3.1` continua
   antes no classpath do fork, e o erro reproduziu.
3. Tentativa 3 (commit `22ea4c765`, com os jars em `ferramentas/nuvem/asm9/`, commit `4a7acf4e6` corrige o gitattributes):
   `-Xbootclasspath/p:<asm 9.1>` no argLine do fork do Surefire. ACCUMULO-3945 virou jaguar2 ok (16 linhas no csv).
   Os quatro jars ASM 9.1 (`asm`, `asm-commons`, `asm-tree`, `asm-analysis`) estão em `ferramentas/nuvem/asm9/`.
   Gravados como binário (`.gitattributes`: `ferramentas/nuvem/asm9/*.jar binary`); o `eol=lf` da pasta corrompia os jars.

Os três lotes que falharam antes da correção 3 estão em `_diagnostico/` (`ACCUMULO-3945_tentativa1_sem_asm9`,
`ACCUMULO-3945_tentativa2_asm9_classpath`), com todos os logs, para comparação.

Causa 2 (LOG4J2-104 api; NÃO resolvida, 2 tentativas gastas). O fork roda e os testes do módulo `api` executam (45 testes,
21 erros de `ClassCastException: SimpleLogger cannot be cast to TestLogger` em `LoggerTest`/`EventLoggerTest`). O
`jacoco.exec` tem 10 KB e as classes do módulo (`MarkerManager`, `AbstractLogger`, ...), mas o `jaguar2.xml` lista os
arquivos-fonte sem nenhuma linha de cobertura, e o `jaguar2.csv` sai com 0 bytes. Não está claro se o problema é o
conjunto de testes com erro (o `TestLogger` ausente) ou a análise da cobertura do módulo. O mesmo injetor funcionou nos
outros 7 bugs. Para resolver é preciso ver a análise do listener (classes do `api/target/classes` pareadas com o exec).

## Arquivos
- `<projeto>/<bug>/`: saída completa de cada bug (maven.log, surefire-reports, jaguar2/, jaguar1/, result.json).
- `resultados.csv`: uma linha por bug.
- `_diagnostico/`: as tentativas que falharam (ACCUMULO-3945, antes da correção).

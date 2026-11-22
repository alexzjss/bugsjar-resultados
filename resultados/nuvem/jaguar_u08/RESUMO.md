# jaguar_u08: diagnóstico do sem_saida (Jaguar 2) e correções

Branch: `jaguar-u08`. Lista: `lotes/jaguar_u08.txt` (9 bugs). Estado final: **9/9 ok** em maven, jaguar2 e jaguar1.

## Causas e correções

| Causa | Bugs afetados | Correção (commit) |
|---|---|---|
| **ASM antigo no classpath de teste.** O projeto põe asm 3.x/5.x no classpath; o JaCoCo 0.8.7 do Jaguar 2 falha com `IncompatibleClassChangeError: ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class` (no ASM 3 `ClassVisitor` é interface). O listener morre em `testRunFinished` e não grava `jaguar2.csv`. | LOG4J2-392, LOG4J2-113, OAK-1270, LOG4J2-813 | ASM 9.1 posto no `-Xbootclasspath/a` do Surefire (`--bootcp` no injetor, cópia do jar pelo `rodar_bug_jaguar.sh`): `6826f81de` |
| **Ordem das dependências (sortpom).** O `maven-sortpom-plugin` ordena pelo escopo efetivo; o injetor usava o escopo declarado, e um `junit` sem escopo no pom caía fora de ordem: `falha_build` no verify. | ACCUMULO-3634, ACCUMULO-3718 | Chave de ordenação usa o escopo do pom efetivo: `ae50e0ec5` |
| **Heap estourado.** O `-Xmx512m` do projeto não cabia a análise do JaCoCo no fim de 1577 testes; a JVM morria com `Java heap space` e o listener não gravava o csv. | OAK-1225 | `-Xmx2g` no fim do argLine do Surefire: `95c684794` |

## Teste de validação

- LOG4J2-813 (log4j-api), antes e depois da correção ASM: `jaguar2=sem_saida` → `jaguar2=ok` (9 linhas no csv).
- ACCUMULO-3634 (server/base): `falha_build` → `ok` com a correção de ordenação.
- OAK-1225 (oak-jcr): `sem_saida` → `ok` com `-Xmx2g` (nova tentativa, pasta e linha anterior zeradas).

## Contagem final (`resultados.csv`)

| Ferramenta | ok | outro |
|---|---|---|
| maven (`status_maven`) | 9 | 0 |
| jaguar2 | 9 | 0 |
| jaguar1 | 9 | 0 |

## Observações

- O injetor de `origin/main` não foi alterado; as correções estão só em `jaguar-u08`.
- Dois testes intermediários (sem as correções de `-Xmx` e ordenação) estão no histórico da branch e foram substituídos pelas tentativas finais.

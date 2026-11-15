# lote1 consolidado (Maven puro, nuvem)

888 bugs pendentes com `precisa_maven=True`, rodados em 15/11/2026 em quatro etapas:

1. sessão principal (`lote1/`) e 10 frentes em paralelo (`lote1_f01`…`f10`): 543 ok;
2. repetição dos 345 que não deram ok, em 30 sessões (`lote1_r01`…`r30`), com o script corrigido (javac 7 etc.): +222;
3. os 37 de flink que davam timeout, em 13 sessões (`lote1_s01`…`s13`), com o Maven rodando como usuário comum: +36.

Vale a execução mais recente de cada bug (flink sem root > repetição > frente > sessão principal); as anteriores ficam
guardadas como histórico. Planilha completa: `resultados_maven.xlsx` (Resumo, Bugs, Execuções, Testes falhando, Estado).

| projeto | bugs | ok | falha_build | timeout | testes executados |
|---|---|---|---|---|---|
| accumulo | 61 | 58 | 3 | 0 | 32.876 |
| camel | 96 | 72 | 24 | 0 | 365.941 |
| commons-math | 88 | 88 | 0 | 0 | 302.566 |
| flink | 64 | 63 | 1 | 0 | 166.159 |
| jackrabbit-oak | 199 | 150 | 49 | 0 | 440.323 |
| logging-log4j2 | 62 | 62 | 0 | 0 | 47.373 |
| maven | 39 | 39 | 0 | 0 | 12.634 |
| wicket | 279 | 269 | 10 | 0 | 359.288 |
| **total** | **888** | **801** | **87** | **0** | **1.727.160** |

## O que ainda não roda

| projeto | causa | bugs |
|---|---|---|
| accumulo | dependência inacessível (SNAPSHOT/repositório) | 3 |
| camel | compilação | 21 |
| camel | dependência inacessível (SNAPSHOT/repositório) | 3 |
| flink | dependência inacessível (SNAPSHOT/repositório) | 1 |
| jackrabbit-oak | dependência inacessível (SNAPSHOT/repositório) | 48 |
| jackrabbit-oak | compilação | 1 |
| wicket | dependência inacessível (SNAPSHOT/repositório) | 4 |
| wicket | outro (pom/reactor) | 4 |
| wicket | compilação | 2 |

- **dependência inacessível**: `*-SNAPSHOT` (jackrabbit 2.6/2.7 do oak etc.) já apagados do repository.apache.org (404
  mesmo com o host liberado); FLINK-2658 precisa do `clj-time` 0.4.1, que só existe no Clojars (bloqueado pelo proxy).
- **camel, compilação**: o `camel-core` exclui o `spring-beans` no pom e o javac (6, 7 ou 8, Maven 3.8 ou 3.9) exige a
  classe `InitializingBean`. Mesmo resultado das rodadas no PC.
- **wicket, 10**: módulo inexistente no reactor (2), erro de pom (4), erro de compilação também no javac 7 (4).

## Correções do `ferramentas/nuvem/rodar_bug.sh`

- mantém o `JAVA_TOOL_OPTIONS` do ambiente (proxy) e usa o JDK 8; mata as JVMs do Surefire órfãs após o `mvn`;
- pula rat (ignoreErrors), jacoco, clirr e yuicompressor; 2ª tentativa com Maven 3.8.8 quando falta plexus-utils;
- 3ª tentativa compilando com o javac do JDK 7 (oficial do Ubuntu 14.04, autorizado pelo usuário) quando o javac 8 dá
  erro de compilação; os testes continuam no JDK 8. Cada bug registra as tentativas em `tentativas.txt` e guarda o log
  da tentativa anterior (`maven_javac8.log.gz`, `maven_mvn39.log.gz`);
- `BUILD_USER=<usuário>` roda o Maven como usuário comum (autorizado pelo usuário): como root, testes do flink que
  esperam falha de permissão (`TaskManagerStartupTest.testIODirectoryNotWritable`) travavam até o timeout;
- `settings_nuvem.xml`: espelha os snapshots da Apache declarados como http:// para https.

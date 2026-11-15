# lote1 consolidado (Maven puro, nuvem)

888 bugs pendentes com `precisa_maven=True` em 15/11/2026, em três rodadas:

1. sessão principal (`lote1/`, 06:18–11:50 UTC) e 10 frentes em paralelo (`lote1_f01`…`f10`, 11:51–13:56 UTC): 543 ok;
2. repetição dos 345 que não deram ok, em 30 sessões em paralelo (`lote1_r01`…`r30`, 14:53–16:20 UTC), com o script corrigido: +222 ok.

Vale a execução mais recente de cada bug (repetição > frente > sessão principal); as anteriores ficam guardadas como histórico.
Planilha completa: `resultados_maven.xlsx` (abas Resumo, Bugs, Execuções, Testes falhando, Estado).

| projeto | bugs | ok | falha_build | timeout | testes executados |
|---|---|---|---|---|---|
| accumulo | 61 | 58 | 3 | 0 | 32.876 |
| camel | 96 | 72 | 24 | 0 | 365.941 |
| commons-math | 88 | 88 | 0 | 0 | 302.566 |
| flink | 64 | 27 | 0 | 37 | 154.205 |
| jackrabbit-oak | 199 | 150 | 49 | 0 | 440.323 |
| logging-log4j2 | 62 | 62 | 0 | 0 | 47.373 |
| maven | 39 | 39 | 0 | 0 | 12.634 |
| wicket | 279 | 269 | 10 | 0 | 359.288 |
| **total** | **888** | **765** | **86** | **37** | **1.715.206** |

## O que ainda não roda

| projeto | causa | bugs |
|---|---|---|
| accumulo | SNAPSHOT inacessível | 3 |
| camel | compilação | 21 |
| camel | SNAPSHOT inacessível | 3 |
| flink | timeout (60 min) | 37 |
| jackrabbit-oak | SNAPSHOT inacessível | 48 |
| jackrabbit-oak | compilação | 1 |
| wicket | SNAPSHOT inacessível | 4 |
| wicket | outro (pom/reactor) | 4 |
| wicket | compilação | 2 |

- **flink, timeout**: travam em `TaskManagerStartupTest`/`JobManagerStartupTest` (flink-runtime, que o `-am` também testa).
  `testIODirectoryNotWritable` espera que o TaskManager falhe num diretório sem permissão de escrita, mas o container
  roda como **root**, que ignora a permissão: o TaskManager sobe e fica esperando para sempre. Rodar o Maven como
  usuário comum resolve; ficou pendente de autorização (criar um usuário no container).
- **SNAPSHOT inacessível**: dependências `*-SNAPSHOT` (jackrabbit 2.6/2.7 do oak etc.) que já foram apagadas do
  repository.apache.org (404 mesmo com o host liberado).
- **camel, compilação**: o `camel-core` exclui o `spring-beans` no pom, e o javac (6, 7 ou 8, com Maven 3.8 ou 3.9) exige
  a classe `InitializingBean`. Mesmo resultado das rodadas no PC.
- **wicket, 10**: módulo inexistente no reactor (2), erro de pom (4), erro de compilação também no javac 7 (4).

## Correções do `ferramentas/nuvem/rodar_bug.sh`

- mantém o `JAVA_TOOL_OPTIONS` do ambiente (proxy) e usa o JDK 8; mata as JVMs do Surefire órfãs após o `mvn`;
- pula rat (ignoreErrors), jacoco, clirr e yuicompressor; 2ª tentativa com Maven 3.8.8 quando falta plexus-utils;
- 3ª tentativa compilando com o javac do JDK 7 (oficial do Ubuntu 14.04, autorizado pelo usuário) quando o javac 8 dá
  erro de compilação — os testes continuam no JDK 8; cada bug registra as tentativas em `tentativas.txt` e guarda o
  log da tentativa anterior (`maven_javac8.log.gz`, `maven_mvn39.log.gz`);
- `settings_nuvem.xml`: espelha os snapshots da Apache declarados como http:// para https.

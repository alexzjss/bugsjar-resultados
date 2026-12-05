# corr5_b: 10 bugs do wicket (Maven com falha de build)

Saídas: Jaguar 1 + Jaguar 2 em `resultados/nuvem/corr5_b/`, Maven puro em `resultados/nuvem/corr5_b_maven/`, fork (matriz) em
`resultados/nuvem/corr5_b_fork/` (cada ferramenta precisa de pasta própria porque todas gravam `result.json` por bug).
Validação: `validar_formatos.py` com as três pastas visíveis (o validador só varre `jaguar_*` e `j2fork_*`; usei links simbólicos temporários).
Resultado: **os 10 bugs ficaram válidos nas quatro ferramentas** (Maven `ok` com testes; Jaguar 2 CSV com linhas; Jaguar 1 XML com requisitos; fork com matriz).

| bug | Maven (testes/falhas) | Jaguar 2 (linhas CSV) | Jaguar 1 (requisitos) | fork (linhas × colunas) |
|---|---|---|---|---|
| WICKET-16_6c5083b4 | ok 446/50 | ok 6399 | ok 11296 | ok 446 × 22786 |
| WICKET-208_b224bad8 | ok 470/56 | ok 6876 | ok 11759 | ok 470 × 24591 |
| WICKET-2334_96330447 | ok 798/1 (3 no módulo) | ok 3 | ok 4 | ok 3 × 385 |
| WICKET-294_5c592d85 | ok 498/54 | ok 7121 | ok 13058 | ok 498 × 26575 |
| WICKET-2993_0b4f78cc | ok 906/8 | ok 83 | ok 14066 | ok 901 × 23319 |
| WICKET-3065_b293b75c | ok 968/0 falhas + 2 erros | ok 44 | ok 14491 | ok 962 × 23678 |
| WICKET-428_4a6a573b | ok 497/54 | ok 7187 | ok 13212 | ok 497 × 26062 |
| WICKET-428_d906576c | ok 498/54 | ok 7162 | ok 13251 | ok 498 × 26064 |
| WICKET-442_246d53c5 | ok 499/56 | ok 7972 | ok 13344 | ok 499 × 26183 |
| WICKET-5701_087c0a26 | ok 1968/1 (8 no módulo) | ok 271 | ok 510 | ok 8 × 853 |

## Causas e correções (em `ferramentas/nuvem/`)

1. **WICKET-16, -208** (`Could not find the selected project in the reactor: wicket`): o checkout não tem `pom.xml` na raiz (só `wicket-parent/` e `wicket/`).
   `ajustes_bug.sh` cria um pom agregador na raiz (módulos `wicket-parent` e o módulo-alvo) para o `-pl <mod> -am` funcionar; `rodar_bug.sh` também
   sabe rodar dentro do módulo. Depois o javac 8 rejeita `ConcurrentHashMap.remove(Object,Object)` (conflito com o default de `Map` do Java 8): cai na
   fallback do javac 7, que só funcionava com `-Dmaven.compiler.source/target` (o padrão 1.8 não existe no javac 7) e com `LC_ALL=C.UTF-8`
   (o teste `WebRequestCodingStrategyTest` usa a classe `NønÅsciiPäge`: com locale ASCII o javac forkado não acha o arquivo). Ambos agora na fallback.
2. **WICKET-294, -428 (x2), -442** (`Non-resolvable parent POM ... wicket-jdk15`): `testing/wicket-threadtest/pom.xml` aponta o pai `wicket-jdk15` por
   `<relativePath>../../pom.xml</relativePath>` (o wicket-parent). Bloco em `ajustes_bug.sh` troca para `../../jdk-1.5/pom.xml` (só esse pom; o reactor inteiro é lido mesmo com `-pl`).
3. **WICKET-2993, -3065** (`maven-compiler-plugin:2.0.2 ... inference variable T has incompatible upper bounds`, ValueMap.java:790): o pom raiz declara o
   compiler plugin sem versão (vira 2.0.2), que ignora o fork do javac 7, e o gatilho da fallback procurava só "COMPILATION ERROR" (o 2.0.2 imprime "Compilation failure").
   `ajustes_bug.sh` fixa a versão 3.1 nesses dois bugs e os três scripts (`rodar_bug.sh`, `rodar_bug_jaguar.sh`, `rodar_bug_j2fork.sh`) passaram a acionar a fallback também com "Compilation failure".
4. **WICKET-5701** (`NO_PAGE_ID has private access in AbstractWebSocketProcessor`): o checkout do bug já traz `WebSocketMessageBroadcastHandler.java`, classe
   que o patch de correção cria (e que usa a constante que só o patch torna não privada); nenhuma outra classe a usa. A referência do dataset rodou os testes
   do módulo mesmo assim. O arquivo é excluído da **compilação** por `<excludes>` no pom do `wicket-native-websocket-core` (arquivo no disco e testes intactos).
5. **WICKET-2334** (`registerContributor ... cannot be applied`): mesmo padrão (`DebugBarInitializer.java` do patch chama método que só o patch cria), mas aqui os 2 testes
   falhos (`StatelessCheckerTest`, "Errors: 2" também na referência) são justamente os que dependem dessa classe. Excluir o arquivo deixava o CSV do Jaguar 2 vazio
   (testes erram antes de cobrir qualquer linha). Solução final: compilar o `wicket-devutils` com o compilador do Eclipse (ecj 3.16, `proceedOnError`, `failOnError=false`):
   a classe é gerada e o método com erro lança "Unresolved compilation problem" em execução. Resultado: Maven `ok`, 3 testes no módulo (1 falha + 2 erros), CSV com 3 linhas.
   O CSV é pequeno por natureza: o módulo-alvo `wicket-devutils` tem só 3 testes.

## Alterou código de teste?
**Não.** Nenhum arquivo de código-fonte ou de teste de bug foi alterado. Mudanças só em arquivos de build do checkout de trabalho (poms: agregador novo,
`relativePath`, versão do compiler plugin, `<excludes>`/ecj em dois módulos), todas registradas em `alteracoes.txt` de cada bug. Para 5701 e 2334 o código-fonte do bug
fica intacto no disco, mas uma classe só do patch deixa de ser compilada normalmente (5701) ou é compilada de forma tolerante a erro (2334).

## Observações
- WICKET-3065: o Maven mostra 0 falhas e 2 erros (`HomePageMapperTest`), os mesmos 2 testes da referência.
- Nos bugs de módulo único (5701, 2334) Jaguar e fork rodam só os testes do módulo-alvo (8 e 3), como nos demais bugs com `-pl`.

# Investigação: Camel no Maven (Bloco D, metade A)

Branch `corr-investigar-camel-a`, base `claude/funny-wright-dse601`. Lista: `lotes/investigar_camel_maven_a.txt` (12 bugs, camel-core).
Resultados completos: `resultados/nuvem/lote1_c90/camel/<bug>/`.

## Sintomas (rodadas anteriores, `lote1`, `lote1_r*`, `j2fork_*`)

- 9 bugs (CAMEL-3388, 3394, 3395, 3428, 3433, 3448, 3498, 3531, 3535): `COMPILATION ERROR`,
  `JmxMBeanAssembler.java:[45,22] error: cannot access InitializingBean` (ou `DefaultManagementAgent.java:[220,27]` em outros).
  Com javac 8 e com javac 7 (tentativa 3): o erro é de classe ausente, não de versão do compilador.
- 3 bugs (CAMEL-3276, 3281, 3314): `Non-resolvable parent POM ... org.apache.camel:camel-parent:pom:2.6-SNAPSHOT`
  e "parent.relativePath points at wrong local POM". O erro aparece antes da compilação, no reactor.

## Hipótese 1: spring-beans fora do classpath de compilação (CONFIRMADA, é a causa do erro de compilação)

- `mvn dependency:tree -pl camel-core -am -Dverbose` (CAMEL-3395): `spring-context:3.0.5.RELEASE` (compile, optional) vem
  **sem** `spring-beans` e sem `spring-core`. O `camel-core/pom.xml` tem `<exclusion>` dos dois. `spring-beans` só aparece com
  escopo `test` (via `spring-aop`). `InitializingBean` está no `spring-beans`, então o javac não acha a superinterface.
- Teste T3 (clone descartável): tirar só a `<exclusion>` do `spring-beans` no `spring-context` -> `mvn -pl camel-core -am test-compile`
  -> **BUILD SUCCESS**.

## Hipótese 2: forçar versão publicada do Spring por -D (REFUTADA)

- O pai define `<spring-version>3.0.5.RELEASE</spring-version>` (existe no Central). Teste T2: `-Dspring-version=3.0.7.RELEASE`
  -> o mesmo `cannot access InitializingBean`. Trocar a versão não muda a exclusão, que é o que tira o `spring-beans`.
- As coordenadas do `<parent>` dos componentes são literais (`2.6-SNAPSHOT`), então `-D` também não serve para o POM pai.

## Hipótese 3: POM pai camel-parent:2.6-SNAPSHOT (CONFIRMADA; a instalação local funciona, a correção escolhida é outra)

- `parent/pom.xml` declara `camel-parent:2.6-SNAPSHOT` (pai `camel:2.6-SNAPSHOT`, raiz). Os componentes (`components/*/pom.xml`,
  `platforms`, `tests`, `examples`...) declaram o mesmo pai **sem** `<relativePath>`, e o padrão `../pom.xml` aponta para o pom errado.
  O pai não existe em nenhum repositório (Central, fusesource, apache, ...).
- Teste T3276a: `mvn -N -f pom.xml install` + `mvn -N -f parent/pom.xml install` num repositório local isolado (`/tmp/m2_t3276`):
  o reactor passa a processar os POMs e chega à compilação do camel-core, onde aparece o erro da hipótese 1.
- Por que não ficou: a instalação vai para o repositório local do Maven, que é `/tmp/m2` na raiz e `/tmp/m2_builder` quando
  o Maven roda como `builder`. O `ajustes_bug.sh` é `source`-ado antes de o `M2` ser definido, então a instalação cairia no
  repositório errado. Escolhida a correção por POM (abaixo), que não depende de repositório.

## Correção adotada (`ferramentas/nuvem/ajustes_bug.sh`, bloco "camel 2.6")

1. Remove a `<exclusion>` de `spring-beans` do `spring-context` (todos os poms do bug que a têm).
2. Põe `<relativePath>` para `parent/pom.xml` nos poms que declaram `camel-parent:2.6-SNAPSHOT` sem `relativePath`.
Ambas são edições de POM dentro do clone, sem tocar no código-fonte. Registradas em `alteracoes.txt` de cada bug.

## Pilotos

| bug | status | testes | passaram | falhas | erros | observação |
|---|---|---|---|---|---|---|
| CAMEL-3276 (POM + spring) | ok | 2961 | 2907 | 2 | 52 | referência: 2911 rodados, 2 falhas, 1 erro; 40 erros são JAXB (abaixo) |
| CAMEL-3395 (spring) | ok | 3052 | 2998 | 1 | 53 | ver resultados |

Os dois pilotos rodaram com o `rodar_bug.sh` real (com `BUILD_USER=builder`), antes da rodada completa.
Os resultados desses pilotos foram descartados e o lote completo foi refeito em `lote1_c90/`.

## Erros que sobram (não são do ajuste)

- `CamelContextAddRouteDefinitionsFromXmlTest` (40 erros, mais `ModelFileGeneratorTest` e `GenerateXmFromCamelContextlTest`):
  `javax.xml.bind.JAXBException ... IllegalAnnotationsException: Class has two properties of the same name "outputs"`
  em `ResequenceDefinition`. É o JAXB do JDK 8 rejeitando a anotação do modelo; a referência do dataset não tem esses erros.
  Fica como diferença de ambiente, a investigar à parte.

# Investigação: camel-core não compila no Maven ("cannot access InitializingBean")

Lista: `lotes/investigar_camel_maven_b.txt` (12 bugs, camel-core, POMs 2.6/2.7/2.8-SNAPSHOT). Branch `corr-investigar-camel-b`.

## Causa raiz (confirmada em CAMEL-3545)
- `camel-core/pom.xml` declara `spring-context` como `optional`, excluindo `spring-beans` e `spring-core`.
- O `spring-aop` (escopo `test`) é o que traz `spring-beans` e `spring-core` ao classpath do projeto.
- `dependency:tree -pl camel-core`: `spring-beans:3.0.5.RELEASE:test`, `spring-core:3.0.5.RELEASE:test`. O `spring-beans`
  não entra no classpath de compilação; `JmxMBeanAssembler.java:49` usa `org.springframework.beans.factory.InitializingBean`.
- Os 12 POMs da lista têm a mesma estrutura (verificado nos 12 POMs).

## Hipóteses testadas, em ordem

1. **spring-beans fora do classpath de compilação** (confirmada). Teste: clone limpo de CAMEL-3545, `spring-beans`
   (`${spring-version}`, escopo compile) declarado antes do `spring-context` no `camel-core/pom.xml`. Resultado:
   `BUILD SUCCESS` no `mvn test -pl camel-core -am`: 3146 testes, 1 falha + 56 erros (ver abaixo).
2. **Versão publicada do Spring por `-D`** (refutada). O parent já usa `spring-version` = 3.0.5.RELEASE (publicada), e
   `-Dspring-version=3.1.4.RELEASE` não muda o escopo: `dependency:tree` continua com `spring-beans` em `test`, e o
   `clean compile` com javac 8 falha com o mesmo `cannot access InitializingBean`. `-D` não adiciona dependência.
3. **POM pai ausente** (não se aplica a esta lista). Os POMs dos 12 bugs apontam para `../parent` (2.6/2.7/2.8-SNAPSHOT)
   que existe no próprio repositório do bug.

## Correção aplicada
`ferramentas/nuvem/ajustes_bug.sh` (bloco "camel-core 2.6-2.8"): quando `camel-core/pom.xml` tem `spring-aop` e
`spring-context` e não declara `spring-beans` fora de `<exclusion>`, insere a dependência `spring-beans` com
`${spring-version}` e escopo `compile`. Não altera o código do bug.

## Observações
- Os 56 erros do piloto são `IllegalAnnotationsException` do JAXB interno do JDK 8
  (`com.sun.xml.internal.bind.v2.ContextFactory`), não relacionados ao Spring; a referência do dataset tem 1 falha.
  Não investigado nesta rodada (fora do Bloco D).

## Resultado por bug (lote1_c91, rodar_bug.sh, um por vez)

- **CAMEL-3545**: `status=ok`. Compila com javac 8 + `spring-beans` compile; 3146 testes, 1 falha + 56 erros
  (referência: 3091 testes, 1 falha). `falhas_extras` = 56 testes de XML/JAXB.
  - Causa dos 56: `IllegalAnnotationsException` do JAXB interno do JDK 8: "Class has two properties of the same name
    'outputs'" em `ResequenceDefinition` (campo `outputs` + `getOutputs()`). Diagnóstico só; não corrigido nesta rodada.
    Próximo passo possível: testar a mesma classe com o JAXB do JDK 7 (`/opt/jdk7`) ou ajustar o acesso JAXB do camel-core.

## Tabela final (lote1_c91, 12 bugs, todos com `status=ok`)

| bug | testes | falhas | erros | ref (testes/falhas/erros) | extras |
|---|---|---|---|---|---|
| 3545 | 3146 | 1 | 56 | 3091/1/0 | 56 (JAXB) |
| 3617 | 3176 | 0 | 56 | 3122/0/1 | 55 (JAXB) |
| 3690 | 3221 | 1 | 55 | 3167/1/0 | 55 (JAXB) |
| 3709 | 3226 | 0 | 2 | 3226/0/1 | 1 |
| 3727 | 3235 | 1 | 1 | 3235/1/0 | 1 |
| 3757 | 3243 | 0 | 2 | 3243/0/1 | 1 |
| 3760 | 3243 | 0 | 6 | 3243/0/5 | 1 |
| 3789 | 3269 | 1 | 1 | 3269/1/0 | 1 |
| 3791 | 3245 | 2 | 2 | 3245/1/1 | 2 |
| 3847 | 3286 | 1 | 1 | 3253/1/0 | 1 |
| 3878 | 3316 | 0 | 3 | 3316/0/2 | 1 |
| 4011 | 3418 | 11 | 0 | 3396/5/0 | 6 |

"Passou" aqui = compila e roda os testes (`status=ok`). Os extras não investigados (além do JAXB) estão em
`result.json`, campo `falhas_extras`. Os 55-56 erros do JAXB ocorrem nos 3 bugs da primeira linha do bloco.

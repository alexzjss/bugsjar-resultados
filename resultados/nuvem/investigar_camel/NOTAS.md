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

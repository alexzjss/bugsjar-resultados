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

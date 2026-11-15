# Resumo Maven consolidado

Bugs: **1158** | anterior(JFLP/pipeline): 106 | maven_puro_2026-11: 80 | nao_executado: 972

## Maven puro (esta rodada): 74 concluidos, 6 em andamento

| status | n |
|---|--:|
| BUILD_FAILURE | 48 |
| BUILD_SUCCESS | 25 |
| em_andamento | 6 |
| timeout | 1 |

### Causa da falha (apenas BUILD_FAILURE/timeout/desconhecido)

| causa | n |
|---|--:|
| rat_licenca | 25 |
| outra/sem classificar | 17 |
| plugin_incompativel | 5 |
| dependencia_nao_resolvida | 2 |

### Por projeto (Maven puro)

| projeto | concluidos | BUILD_SUCCESS | falha | timeout | testes | falhas+erros | tempo medio (s) |
|---|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 74 | 25 | 48 | 1 | 1507 | 22 | 196 |

### Plugins/goals que mais derrubam

| goal | n |
|---|--:|
| org.apache.rat:apache-rat-plugin:0.10:check | 18 |
| org.codehaus.mojo:exec-maven-plugin:1.2:exec | 11 |
| org.apache.rat:apache-rat-plugin:0.11:check | 7 |
| org.apache.maven.plugins:maven-dependency-plugin:3.7.0:copy-dependencies | 2 |
| org.codehaus.mojo:exec-maven-plugin:1.2.1:exec | 1 |
| org.apache.maven.plugins:maven-remote-resources-plugin:1.3:process | 1 |
| org.apache.maven.plugins:maven-surefire-plugin:2.12.4:test | 1 |
| org.apache.maven.plugins:maven-compiler-plugin:2.5.1:testCompile | 1 |
| org.codehaus.mojo:exec-maven-plugin:1.1.1:exec | 1 |

## Todas as origens: bugs com Maven OK por projeto

| projeto | bugs | Maven OK | nao executado |
|---|--:|--:|--:|
| accumulo | 98 | 29 | 10 |
| camel | 147 | 0 | 139 |
| commons-math | 147 | 58 | 89 |
| flink | 70 | 5 | 64 |
| jackrabbit-oak | 278 | 3 | 272 |
| logging-log4j2 | 81 | 5 | 74 |
| maven | 48 | 6 | 42 |
| wicket | 289 | 2 | 282 |

# Maven puro em lotes - resumo (2026-11-15T02:34:59)

Uma linha por bug em `resultados.csv`; saida completa em `out/<projeto>/<bug>/`.

| projeto | bugs | antes | rodados | ok | ref=ok | ref=dif | falha_build | timeout | outros | pendentes | horas de Maven |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 98 | 36 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 61 | 0.1 |
| camel | 147 | 0 | 77 | 51 | 32 | 19 | 26 | 0 | 0 | 70 | 29.0 |
| commons-math | 147 | 58 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 88 | 0.0 |
| flink | 70 | 5 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 64 | 0.0 |
| jackrabbit-oak | 278 | 3 | 125 | 76 | 74 | 2 | 47 | 2 | 0 | 150 | 6.4 |
| logging-log4j2 | 81 | 5 | 16 | 14 | 14 | 0 | 0 | 2 | 0 | 60 | 1.5 |
| maven | 48 | 6 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 39 | 0.0 |
| wicket | 289 | 2 | 69 | 8 | 8 | 0 | 61 | 0 | 0 | 218 | 2.2 |
| TOTAL | 1158 | 115 | 293 | 155 | 133 | 22 | 134 | 4 | 0 | 750 | 39.4 |

- **antes**: ja testados em rodadas antigas (nao repetidos). **ok**: build passou e os testes do modulo do patch rodaram.
- **ref=ok**: todos os testes que falham na referencia do dataset (`.bugs-dot-jar/test-results.txt`) tambem falharam aqui. **ref=dif**: algum nao falhou.

## Nao-ok por causa

| projeto | causa | n | exemplo |
|---|---|--:|---|
| camel | compilacao | 21 | `bugs-dot-jar_CAMEL-3388_0919a0f6`: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.3.2:compile (default-compile) on project camel-core: Compila |
| camel | dependencia | 5 | `bugs-dot-jar_CAMEL-3276_205420e2`: [ERROR]     Non-resolvable parent POM for org.apache.camel:camel-ejb:2.6-SNAPSHOT: The following artifacts could not be resolved: org.apache |
| jackrabbit-oak | dependencia | 44 | `bugs-dot-jar_OAK-1024_2b5d3afb`: [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:0.10-SN |
| jackrabbit-oak | timeout | 2 | `bugs-dot-jar_OAK-1668_63070cf9`:  |
| jackrabbit-oak | plugin_incompativel | 2 | `bugs-dot-jar_OAK-225_e33328e0`: [ERROR] Failed to execute goal org.apache.felix:maven-scr-plugin:1.7.4:scr (generate-scr-scrdescriptor) on project oak-mk: Execution generat |
| jackrabbit-oak | compilacao | 1 | `bugs-dot-jar_OAK-1186_52372042`: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.3.2:compile (default-compile) on project oak-core: Compilati |
| logging-log4j2 | timeout | 2 | `bugs-dot-jar_LOG4J2-177_f91ce934`:  |
| wicket | compilacao | 45 | `bugs-dot-jar_WICKET-1619_b154d12f`: [ERROR] Error resolving version for plugin 'org.apache.maven.plugins:maven-compiler-plugin' from the repositories [local (E:\bjm\repo), cent |
| wicket | dependencia | 14 | `bugs-dot-jar_WICKET-1718_bb7f9cf5`: [ERROR]     Non-resolvable parent POM for org.apache.wicket:wicket-parent:7.0.0-SNAPSHOT: The following artifacts could not be resolved: org |
| wicket | jdk_incompativel | 1 | `bugs-dot-jar_WICKET-16_6c5083b4`: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.15.0:compile (default-compile) on project wicket: Compilatio |
| wicket | fork_teste | 1 | `bugs-dot-jar_WICKET-208_b224bad8`: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.4:test (default-test) on project wicket:  |

## Goals que mais derrubam

| goal | n |
|---|--:|
| org.apache.maven.plugins:maven-compiler-plugin:2.3.2:compile | 39 |
| org.apache.maven.plugins:maven-compiler-plugin:3.15.0:compile | 25 |
| org.apache.felix:maven-scr-plugin:1.7.4:scr | 2 |
| org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile | 2 |
| org.apache.maven.plugins:maven-surefire-plugin:3.5.4:test | 1 |
| org.apache.maven.plugins:maven-surefire-plugin:2.6:test | 1 |

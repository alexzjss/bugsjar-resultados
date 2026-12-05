# Rodada de correção: consolidação

Gerado em 2026-12-05 pela branch `corr-consolidado`, a partir de `claude/funny-wright-dse601`. Fonte: `dados/validacao_formatos.csv` (antes: versão da base; depois: regenerada nesta consolidação) e os `result.json` de `resultados/nuvem/<lote>/`.

## 1. Bugs válidos por ferramenta, antes e depois

Válido = a saída passa na validação de conteúdo (`validar_formatos.py`), não o campo `status`. Maven = `status` `ok` do `result.json`.

**Todos os 1158 bugs**

| ferramenta | válidos antes | válidos depois | variação |
|---|---:|---:|---:|
| Maven | 1071 / 1158 | 1125 / 1158 | +54 |
| Jaguar 2 | 987 / 1158 | 1105 / 1158 | +118 |
| Jaguar 1 | 1028 / 1158 | 1116 / 1158 | +88 |
| fork (matriz) | 962 / 1158 | 1122 / 1158 | +160 |

**Só os 246 bugs que a rodada de correção tocou** (união dos lotes `lote1_c*`, `jaguar_c*`, `j2fork_c*`)

| ferramenta | antes | depois | variação |
|---|---:|---:|---:|
| Maven | 159 / 246 | 213 / 246 | +54 |
| Jaguar 2 | 78 / 246 | 196 / 246 | +118 |
| Jaguar 1 | 116 / 246 | 204 / 246 | +88 |
| fork (matriz) | 51 / 246 | 211 / 246 | +160 |

Maven, nos 246: a coluna `maven_ok` de `validacao_formatos.csv` vem do melhor resultado acumulado de todas as rodadas (`maven_melhor` de `estado_bugs.csv`), não do lote de correção. Por isso o "depois" do Maven acima usa o `status` do próprio `result.json` da correção (se houver mais de um resultado para o bug, vale o `ok` se algum for ok). Dos 246, 3 não têm nenhum `result.json` (ficam com o valor da base). Nos 139 bugs com mais de um resultado da correção, 5 têm status divergentes entre as gerações.

Mudança do Maven fora dos 246: nenhuma (o total depois usa o valor da base para esses bugs).

## 2. Bugs que continuam inválidos (grupo de correção)

76 bugs do grupo têm pelo menos uma ferramenta inválida. Causa: status do `result.json` do Maven/Jaguar, ou o defeito encontrado pela validação (`csv_vazio`, `sem_csv`, `sem_xml`, `sem_matriz`, `linhas_irregulares` etc.). "não rodou" = o Maven falhou e o Jaguar nem começou.

Inválidos por ferramenta no grupo: Maven 33, Jaguar 2 50, Jaguar 1 42, fork 35.

| projeto | bug | lote(s) | inválido em | causa |
|---|---|---|---|---|
| accumulo | bugs-dot-jar_ACCUMULO-151_b007b22e | jaguar_c01 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-1544_0cf2ff72 | j2fork_c07, jaguar_c06 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| accumulo | bugs-dot-jar_ACCUMULO-178_2f0643a9 | jaguar_c02, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-178_efef09b0 | jaguar_c03 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-218_15476a0d | jaguar_c04, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-218_3d55560a | jaguar_c05 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-3077_17654199 | j2fork_c05, jaguar_c03 | Maven; Jaguar 2 | build: Failed to execute goal on project accumulo-test: Could not resolve dependencies for project org.apache.accumul / Jaguar 2 sem_saida (csv_vazio) |
| accumulo | bugs-dot-jar_ACCUMULO-334_9d8cc45d | jaguar_c06 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-3383_97f16db4 | jaguar_c05 | Jaguar 2 | Jaguar 2 sem_saida (sem_csv) |
| accumulo | bugs-dot-jar_ACCUMULO-366_db4a291f | lote1_c02 | Maven; Jaguar 2; Jaguar 1 | build: There are test failures. / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) |
| accumulo | bugs-dot-jar_ACCUMULO-412_5594b2e0 | lote1_c02 | Maven; Jaguar 2; Jaguar 1 | build: There are test failures. / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) |
| accumulo | bugs-dot-jar_ACCUMULO-412_be2fdba7 | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: There are test failures. / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork não rodou (Maven falhou) |
| accumulo | bugs-dot-jar_ACCUMULO-414_116d5928 | jaguar_c07, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-414_ebf22df0 | jaguar_c08 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-633_8dad5e0f | jaguar_c09, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-776_dc9f23d9 | jaguar_c10, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-795_9453bcfa | jaguar_c11 | Maven; Jaguar 1 | build: Plugin org.apache.maven.plugins:maven-remote-resources-plugin:1.2.1 or one of its dependencies could not be re / Jaguar 1 sem_classes (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-821_a450ac2f | jaguar_c01 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| accumulo | bugs-dot-jar_ACCUMULO-907_4aeaeb2a | jaguar_c02, jaguar_c94 | Jaguar 1 | Jaguar 1 timeout (sem_xml) |
| flink | bugs-dot-jar_FLINK-1705_5308ac83 | j2fork_c04, jaguar_c04 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| flink | bugs-dot-jar_FLINK-2412_a56aad74 | j2fork_c02, jaguar_c05 | fork | fork matriz  (coverageMatrix:sem_colunas_de_codigo+sem_arquivo_colunas) |
| flink | bugs-dot-jar_FLINK-2484_d738430c | j2fork_c05, jaguar_c07 | Jaguar 2 | Jaguar 2 falha_build (csv_vazio) |
| flink | bugs-dot-jar_FLINK-2658_ce68cbd9 | lote1_c01 | Jaguar 2; Jaguar 1; fork | Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (coverageMatrix:sem_colunas_de_codigo+sem_arquivo_colunas) |
| flink | bugs-dot-jar_FLINK-2734_8b40bb7a | j2fork_c03, jaguar_c08 | Jaguar 2 | Jaguar 2 falha_build (csv_vazio) |
| flink | bugs-dot-jar_FLINK-2802_88a97768 | j2fork_c04, jaguar_c09 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| jackrabbit-oak | bugs-dot-jar_OAK-1081_4ce4e3c9 | j2fork_cm01, jaguar_cm01 | Jaguar 2; fork | Jaguar 2 sem_saida (sem_csv) / fork matriz ok (coverageMatrix:linhas_irregulares+nomes1374!=linhas1376) |
| jackrabbit-oak | bugs-dot-jar_OAK-1093_d7f0f180 | j2fork_cm01 | Maven; fork | Maven timeout / fork matriz ok (coverageMatrix:linhas_irregulares+nomes1256!=linhas1262) |
| jackrabbit-oak | bugs-dot-jar_OAK-1096_be44b816 | j2fork_cm01, jaguar_cm01 | Jaguar 2 | Jaguar 2 sem_saida (sem_csv) |
| jackrabbit-oak | bugs-dot-jar_OAK-1186_52372042 | j2fork_c04, jaguar_c03, lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: COMPILATION ERROR : / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-1216_e403e003 | j2fork_cm01, jaguar_cm01 | Jaguar 2; fork | Jaguar 2 sem_saida (sem_csv) / fork matriz ok (coverageMatrix:linhas_irregulares+nomes1501!=linhas1510) |
| jackrabbit-oak | bugs-dot-jar_OAK-1225_3535afe2 | j2fork_cm02 | fork | fork matriz ok (coverageMatrix:linhas_irregulares+nomes1497!=linhas1502) |
| jackrabbit-oak | bugs-dot-jar_OAK-1227_117b0a3d | j2fork_cm02, jaguar_cm02 | Jaguar 2; fork | Jaguar 2 timeout (sem_csv) / fork matriz ok (coverageMatrix:linhas_irregulares+nomes1494!=linhas1501) |
| jackrabbit-oak | bugs-dot-jar_OAK-1789_07646fba | j2fork_c04, jaguar_c07, lote1_c01 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| jackrabbit-oak | bugs-dot-jar_OAK-2047_a0a495f0 | j2fork_c03, jaguar_c04, lote1_c01 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| jackrabbit-oak | bugs-dot-jar_OAK-2047_ca63fdf3 | j2fork_c04, jaguar_c05, lote1_c02 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| jackrabbit-oak | bugs-dot-jar_OAK-3872_c13708e3 | jaguar_cm02 | Jaguar 2 | Jaguar 2 sem_saida (sem_csv) |
| jackrabbit-oak | bugs-dot-jar_OAK-3897_94c6c575 | j2fork_cm02, jaguar_cm02 | Jaguar 2; fork | Jaguar 2 sem_saida (csv_vazio) / fork matriz ok (coverageMatrix:linhas_irregulares+nomes2867!=linhas2878) |
| jackrabbit-oak | bugs-dot-jar_OAK-4036_f4324736 | j2fork_c03, jaguar_c11, lote1_c02 | Maven | build: There are test failures. |
| jackrabbit-oak | bugs-dot-jar_OAK-4166_374e3f3d | j2fork_c04, jaguar_c03, lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4300_06c367af | j2fork_c05, jaguar_c04, lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4351_59a83d23 | j2fork_c06, jaguar_c05, lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4359_002c5845 | j2fork_c07, jaguar_c06, lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4397_e33516d5 | j2fork_c01, jaguar_c07, lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4420_d645112f | j2fork_c02, jaguar_c08, lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal on project oak-jcr: Could not resolve dependencies for project org.apache.jackrabbit:oa / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| jackrabbit-oak | bugs-dot-jar_OAK-4431_7441a3d5 | j2fork_c03, jaguar_c09, lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Plugin org.jacoco:jacoco-maven-plugin:0.7.1.201405082137 or one of its dependencies could not be resolved: / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-104_3b12e13d | jaguar_c07 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-1058_c8fd3c53 | jaguar_c08 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-1061_86d8944f | jaguar_c09 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-1402_7792679c | j2fork_c01, jaguar_c11 | Jaguar 2 | Jaguar 2 timeout (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-147_17296089 | j2fork_c03, jaguar_c07 | Maven; Jaguar 1 | Maven timeout / Jaguar 1  (sem_xml) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-378_ef8517e4 | j2fork_c06, jaguar_c07 | Jaguar 2; Jaguar 1 | Jaguar 2  (sem_csv) / Jaguar 1  (sem_xml) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-410_8f0c4871 | jaguar_c11 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-470_50340d0c | j2fork_c06, jaguar_c07 | Jaguar 2; Jaguar 1 | Jaguar 2  (sem_csv) / Jaguar 1  (sem_xml) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-56_3eb44094 | jaguar_c03 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| logging-log4j2 | bugs-dot-jar_LOG4J2-793_73400bfb | jaguar_c05 | Jaguar 2 | Jaguar 2 sem_saida (csv_vazio) |
| wicket | bugs-dot-jar_WICKET-128_7e1000dd | j2fork_c01 | Maven; fork | build: Could not find the selected project in the reactor: wicket @ / fork matriz falha_build (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-1619_b154d12f | j2fork_c02, jaguar_c08 | fork | fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-16_3431e60d | j2fork_c07, jaguar_c09 | Maven; Jaguar 2; Jaguar 1; fork | build: Could not find the selected project in the reactor: wicket @ / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-16_6c5083b4 | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Could not find the selected project in the reactor: wicket @ / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-172_99e22ce4 | j2fork_c04 | Maven; fork | build: Could not find the selected project in the reactor: wicket @ / fork matriz falha_build (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2033_420ac965 | j2fork_c02 | fork | fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-208_b224bad8 | lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Could not find the selected project in the reactor: wicket @ / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2202_24ac1a35 | j2fork_c02 | fork | fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2334_96330447 | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: COMPILATION ERROR : / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2882_ebe56869 | j2fork_c01, jaguar_c05 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on proje / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz falha_build (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-294_5c592d85 | lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Some problems were encountered while processing the POMs: / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2961_3d8c9d75 | j2fork_c02, jaguar_c08 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on proje / Jaguar 2 falha_build (sem_csv) / Jaguar 1 sem_classes (sem_xml) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-2993_0b4f78cc | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on proje / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-3065_b293b75c | lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on proje / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-428_4a6a573b | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Some problems were encountered while processing the POMs: / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-428_d906576c | lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: Some problems were encountered while processing the POMs: / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-442_246d53c5 | lote1_c02 | Maven; Jaguar 2; Jaguar 1; fork | build: Some problems were encountered while processing the POMs: / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |
| wicket | bugs-dot-jar_WICKET-5102_d110e307 | jaguar_c09 | Jaguar 1 | Jaguar 1 ok, mas XML sem requirements (xml_sem_requirements) |
| wicket | bugs-dot-jar_WICKET-5662_9aec4f33 | j2fork_c03, jaguar_c10 | Maven | Maven sem_testes |
| wicket | bugs-dot-jar_WICKET-5686_8e794fc4 | j2fork_c07, jaguar_c11 | Maven | Maven sem_testes |
| wicket | bugs-dot-jar_WICKET-5701_087c0a26 | lote1_c01 | Maven; Jaguar 2; Jaguar 1; fork | build: COMPILATION ERROR : / Jaguar 2 não rodou (Maven falhou) / Jaguar 1 não rodou (Maven falhou) / fork matriz  (sem_matriz) |

Bugs do grupo sem nenhum `result.json` (não rodaram ou o lote parou): logging-log4j2/bugs-dot-jar_LOG4J2-143_1461f1f6, wicket/bugs-dot-jar_WICKET-2033_420ac965, wicket/bugs-dot-jar_WICKET-2202_24ac1a35.

## 3. Lotes parciais ou ausentes

| lote | esperado | com result.json | situação |
|---|---:|---:|---|
| j2fork_c02 | 25 | 16 | INCOMPLETO |
| jaguar_c07 | 15 | 12 | INCOMPLETO |
| jaguar_c94 | 6 | 3 | PARCIAL (rodando/parado) |

Branches pedidas e inexistentes no remoto: `corr-jaguar_c92`, `corr-jaguar_c93`, `corr-jaguar_c94`, `corr-j2fork_c92`, `corr-j2fork_c93` (esses lotes só têm `corr2-`). Não mescladas por instrução: `corr-investigar-camel-a`, `corr-investigar-camel-b`.

`jaguar_c94`: mesclado o que existe (`corr2-jaguar_c94`, 3 de 6). Marcado como **PARCIAL**.


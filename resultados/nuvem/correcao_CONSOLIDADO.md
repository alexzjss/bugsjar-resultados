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


---

## 3. Fechamento (2026-12-05): inclui `jaguar_c94`, oak-jcr e sem_saida

Gerado a partir de `dados/validacao_formatos.csv` regenerado na branch de trabalho depois de mesclar `corr-consolidado`, `corr3-oakjcr`, `corr3-semsaida` e `corr2-jaguar_c94`. Números medidos por `validar_formatos.py`, não estimados.

| ferramenta | antes da rodada | depois | variação |
|---|---:|---:|---:|
| Maven | 1071 / 1158 | 1136 / 1158 | +65 |
| Jaguar 2 | 987 / 1158 | 1115 / 1158 | +128 |
| Jaguar 1 | 1028 / 1158 | 1120 / 1158 | +92 |
| fork (matriz) | 962 / 1158 | 1126 / 1158 | +164 |

Bugs válidos nas quatro ferramentas ao mesmo tempo (Maven ok + Jaguar 2 + Jaguar 1 + fork): ver `dados/validacao_formatos.csv`; Jaguar 2, Jaguar 1 e fork juntos: 1091 de 1158.

### Correções de script que entraram nesta etapa
- `ajustes_bug.sh`: Camel (exclusão do `spring-beans` e `relativePath` do pai) e oak-jcr (`jackrabbit-jcr-tests` SNAPSHOT inexistente): 24 + 4 bugs destravados.
- `rodar_lote_jaguar.sh`: `J1_TIMEOUT_S` padrão 10800 (antes sobrescrevia para 3600).
- `rodar_bug_jaguar.sh` / `rodar_bug_j2fork.sh` / `injetar_jaguar2.py`: passos 7 (ASM + heap), 8 (PowerMock, `inclnolocationclasses=true`) e 9 (fixture do oak-upgrade refeita a cada teste).

### Ressalvas
- **Passo 9 altera código de teste** (só na cópia de trabalho, registrado em `alteracoes.txt`): OAK-1789 e OAK-2047 (2 variantes). A cobertura por teste desses 3 bugs não é a do benchmark original; trate-os como "válidos com alteração de teste".
- **Jaguar 1 no accumulo**: os 6 bugs do `jaguar_c94` deram timeout mesmo com 3 h; aumentar o limite não resolve. Causa não investigada.
- **Oak sem heap** (OAK-1081, 1093, 1096, 1216, 1225, 1227, 3872, 3897): continua sem solução com `-Xmx6g`.
- Os resultados de oak-jcr e sem_saida foram copiados para `lote1_c95`, `jaguar_c95`, `j2fork_c95` e `jaguar_c96` (nomes que os loaders reconhecem); as pastas originais `corr3_*` continuam.
- **Jaguar 2 `sem_saida`, causa por bug** (detalhes em `resultados/nuvem/corr3_semsaida/CAUSAS.md`; lotes copiados também para `j2fork_c96`): o Jaguar 2 só escreve no CSV as linhas cobertas por teste que falha. OAK-1789 e OAK-2047 (x2): o teste que falha não é o primeiro da classe e a cópia do repositório (onde está o patch) roda só no primeiro; correção = passo 9. FLINK-2802 e ACCUMULO-3383: PowerMock, classes sem CodeSource; correção = passo 8. FLINK-1705: ASM depois do OOM; passo 7 (testado só por inspeção e `bash -n`; na repetição o passo 5 já resolveu).
- **ACCUMULO-3383**: o CSV sai (64 linhas), mas sem nenhuma linha da classe do patch (`AccumuloVFSClassLoader` é a de `@PrepareForTest`, reescrita pelo PowerMock; o `Analyzer` não casa o ID). Conta como formato válido, mas o ranking não localiza o patch.
- **ACCUMULO-1544**: continua `sem_saida` por natureza: o único erro é `@BeforeClass` do `MiniAccumuloClusterTest` (o MiniAccumulo não sobe no contêiner), e o Jaguar 2 só enxerga falha por método. O fork gera a matriz (3 linhas, sem linha de falha).
- **No fork**, os bugs do OAK-1789/2047 saíram na 1ª tentativa, sem alterar teste: a alteração do passo 9 vale só para os CSVs do Jaguar 2.

---

## 4. Jaguar 1 no accumulo (corr4, 2026-12-05)

**Causa**: o Jaguar 1 roda o JUnit direto, sem as `<environmentVariables>` que o Surefire passa à JVM de teste. Nos bugs do accumulo faltava `ACCUMULO_HOME`; sem ele o `AccumuloClassLoader` monitora `/lib/ext` (inexistente), a thread `AccumuloFilesystemAlterationMonitor` morre com NPE e o primeiro teste que carrega classe espera para sempre. **Correção**: `ferramentas/nuvem/env_surefire.py` lê as variáveis do pom efetivo e `rodar_bug_jaguar.sh` as passa ao JaguarRunner (`ambienteN.txt` registra). Os 12 bugs do accumulo com Jaguar 1 em timeout (lote `jaguar_c97`) passaram em 30-34 s cada, sem excluir testes. O aumento do timeout para 10800 s não era a solução.

Situação medida depois (`validar_formatos.py`, 1158 bugs):

| ferramenta | antes da rodada | depois |
|---|---:|---:|
| Maven | 1071 | 1140 |
| Jaguar 2 | 987 | 1115 |
| Jaguar 1 | 1028 | 1132 |
| fork (matriz) | 962 | 1126 |

Jaguar 2, Jaguar 1 e fork juntos: 1103 bugs. Jaguar 1 ainda inválido (12): ACCUMULO-795, OAK-1186, 4397, 4420, 4431, LOG4J2-147, 378, 470, WICKET-16, 2882, 2961, 5102 (sem_xml, exceto WICKET-5102 `xml_sem_requirements`); causas não investigadas além do que consta nos RESUMO.md dos lotes.

## 5. Relatório final (2026-12-05)

Planilha: `resultados/resultados_ferramentas.xlsx` (1158 bugs). Medição por conteúdo (`dados/validacao_formatos.csv`):

| Ferramenta | Antes da rodada | Final | Inválidos | Não rodou |
|---|---|---|---|---|
| Maven | 1071 | 1140 ok | 18 falha_build | 0 |
| Jaguar 2 | 987 | 1115 | 29 | 14 |
| Jaguar 1 | 1028 | 1132 | 12 | 14 |
| Fork c3nt4ur1 | 962 | 1126 | 30 | 2 |

Válidos nas três ferramentas ao mesmo tempo (J2 + J1 + fork): 1103.

### Lotes incompletos (a rodar de novo)
- `j2fork_c02`: 16 de 25 resultados. Faltam FLINK-2412, LOG4J2-143/310/398/492, WICKET-1619/2033/2202/2961. Os LOG4J2 já estão válidos de rodadas anteriores. FLINK-2412 e WICKET-1619/2033/2202 seguem com fork inválido.
- `jaguar_c07`: 12 de 15. Faltam LOG4J2-147/378/470 (Jaguar 1 inválido nos três; Jaguar 2 inválido em 378 e 470).

### Não resolvido
- ACCUMULO-3383: CSV com formato válido, mas sem nenhuma linha do patch (divergência de IDs PowerMock/Javassist).
- ACCUMULO-1544: sem saída, a falha está em `@BeforeClass`.
- Heap do Oak (OAK-1081, 1093, 1096, 1216, 1225, 1227, 3872, 3897): sem solução com `-Xmx6g`.
- 12 bugs com Jaguar 1 inválido (sem_xml): ACCUMULO-795, OAK-1186, 4397, 4420, 4431, LOG4J2-147, 378, 470, WICKET-16, 2882, 2961, 5102. Causa não investigada.
- 18 bugs com falha de build no Maven.

### Ressalvas
- O passo 9 (fixture do oak-upgrade) altera o código de teste apenas na cópia de trabalho. OAK-1789 e OAK-2047 (x2) são válidos "com alteração de teste", só no Jaguar 2.
- O passo 7 (ASM após OOM) foi testado só por inspeção e `bash -n`.
- A consolidação feita pelo haiku (170/246 válidos) foi superada pelos números da tabela acima.

## 6. Fechamento da rodada final (2026-12-05, `corr5` e `corr6`)

Medição por conteúdo (`dados/validacao_formatos.csv`, planilha `resultados/resultados_ferramentas.xlsx`): **1158 de 1158 bugs válidos em Maven,
Jaguar 1, Jaguar 2 e fork**. Evolução: Maven 1071 → 1140 → 1158; Jaguar 1 1028 → 1132 → 1158; Jaguar 2 987 → 1115 → 1158; fork 962 → 1126 → 1158.

Rodada `corr5` (6 lotes, 56 bugs pendentes) e `corr6` (15 lotes, 25 bugs que sobraram em Jaguar 2 e fork). Todas as branches foram mescladas
(conflitos só em `ajustes_bug.sh`, `rodar_bug_jaguar.sh` e `injetar_jaguar2.py`, resolvidos mantendo os dois lados).

### Causas corrigidas nesta etapa
- Maven (18 bugs): pom do wicket 1.3 (`relativePath`), pom agregador ausente na raiz, `maven-compiler-plugin` 2.0.2 que ignora o javac 7, classes que só existem
  por causa do patch (WICKET-2334, 5701, OAK-1186 `ResetDiff.java`), locale com nome de arquivo de teste não ASCII (WICKET-16).
- Heap do Oak (8 bugs): `-Xmx` maior no injetor de `argLine` (corr5_d).
- Jaguar 1 sem XML: `SocketReconnectTest` do log4j2 trava com uma JVM só (excluído só na rodada Jaguar/fork), JUnit do projeto na frente no classpath (WICKET-5102).
- Jaguar 2 com CSV vazio: listener que não zera a cobertura no `testStarted` (LOG4J2-104), listener de falha de `@BeforeClass` (ACCUMULO-1544),
  fase `package` e classes extras (ACCUMULO-3077), várias execuções do Surefire (LOG4J2-1058/1061/410/793), repetição só dos métodos que falham (LOG4J2-56).
- Fork: pom agregador e compiler-plugin nos bugs do wicket 1.3 a 1.5 (matrizes geradas).
- Defeito de contagem: o CSV do Jaguar 2 não tem cabeçalho, mas `tem_j2` e os resumos descontavam uma linha (afetava CSV de uma só linha).

### Ressalvas (resultado válido, mas não é a execução "pura")
- Alteram código **na cópia de trabalho** (registrado em `alteracoes.txt` do bug): OAK-1789 e OAK-2047 (x2) (passo 9, fixture de teste, só Jaguar 2),
  LOG4J2-410 (`SerializeTest`, atribuições dos campos movidas para dentro do teste), LOG4J2-793 (código de **produção**: `try/catch` em volta do `return`
  de `getMarker`, para o JaCoCo marcar as linhas).
- Quatro bugs do LOG4J2 (143, 310, 398, 492) têm matriz do fork parcial (timeout).
- Em vários bugs o Jaguar roda com exclusões de teste ou execuções parciais do Surefire; o `RESUMO.md` de cada lote em `resultados/nuvem/corr5_*` e `corr6_*` diz quais.
- Os scripts `estado_bugs.py` e `validar_formatos.py` agora leem as pastas `corr5_?`, `corr5_?_fork`, `corr5_?_maven`, `corr6_*`, `jaguar_corr*` e `j2fork_corr*`.

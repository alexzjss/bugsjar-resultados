# Listagem consolidada das execucoes

Gerado em: **2026-11-05 07:04:23**

Gerado por `_tools/consolidar.py` a partir de fontes somente leitura (JFLP Studio e pipeline PowerShell).

## Totais

- Bugs distintos listados (JFLP e pipeline): **190**
- Bugs distintos com pelo menos um sucesso consolidado: **116**
  - maven: **83**
  - jaguar1: **77**
  - jaguar2: **53**

## Resumo JFLP Studio (bugs por projeto e ferramenta)

| Projeto | Ferramenta | Bugs tentados | Com sucesso | Sem sucesso | Execucoes |
|---|---|---:|---:|---:|---:|
| accumulo | maven | 8 | 4 | 4 | 8 |
| accumulo | jaguar1 | 4 | 3 | 1 | 4 |
| accumulo | jaguar2 | 12 | 7 | 5 | 21 |
| camel | maven | 8 | 0 | 8 | 8 |
| camel | jaguar1 | 3 | 1 | 2 | 3 |
| camel | jaguar2 | 11 | 3 | 8 | 19 |
| commons-math | maven | 58 | 47 | 11 | 61 |
| commons-math | jaguar1 | 58 | 58 | 0 | 60 |
| commons-math | jaguar2 | 12 | 12 | 0 | 17 |
| flink | maven | 6 | 5 | 1 | 6 |
| flink | jaguar1 | 4 | 4 | 0 | 4 |
| flink | jaguar2 | 12 | 6 | 6 | 22 |
| jackrabbit-oak | maven | 6 | 3 | 3 | 6 |
| jackrabbit-oak | jaguar1 | 3 | 2 | 1 | 3 |
| jackrabbit-oak | jaguar2 | 12 | 9 | 3 | 24 |
| logging-log4j2 | maven | 7 | 5 | 2 | 7 |
| logging-log4j2 | jaguar1 | 2 | 2 | 0 | 2 |
| logging-log4j2 | jaguar2 | 10 | 0 | 10 | 23 |
| maven | maven | 6 | 6 | 0 | 7 |
| maven | jaguar1 | 4 | 4 | 0 | 5 |
| maven | jaguar2 | 12 | 12 | 0 | 13 |
| wicket | maven | 7 | 2 | 5 | 7 |
| wicket | jaguar1 | 4 | 3 | 1 | 4 |
| wicket | jaguar2 | 12 | 4 | 8 | 23 |
| **TOTAL** | maven | 106 | 72 | 34 | 110 |
| **TOTAL** | jaguar1 | 82 | 77 | 5 | 85 |
| **TOTAL** | jaguar2 | 93 | 53 | 40 | 162 |

## Resumo pipeline PowerShell (bugs por projeto e ferramenta)

Jaguar 2 nao existe no pipeline. Pastas sem summary.json nao entram na contagem de sucesso.

| Projeto | Ferramenta | Bugs tentados | Com sucesso | Sem sucesso | Pastas sem summary.json |
|---|---|---:|---:|---:|---:|
| accumulo | maven | 4 | 1 | 3 | 0 |
| accumulo | jaguar1 | 4 | 0 | 4 | 0 |
| camel | maven | 4 | 0 | 4 | 20 |
| camel | jaguar1 | 4 | 0 | 4 | 20 |
| commons-math | maven | 58 | 58 | 0 | 0 |
| commons-math | jaguar1 | 57 | 57 | 0 | 0 |
| flink | maven | 3 | 0 | 3 | 1 |
| flink | jaguar1 | 3 | 0 | 3 | 1 |
| jackrabbit-oak | maven | 3 | 0 | 3 | 1 |
| jackrabbit-oak | jaguar1 | 3 | 0 | 3 | 1 |
| logging-log4j2 | maven | 4 | 1 | 3 | 19 |
| logging-log4j2 | jaguar1 | 4 | 0 | 4 | 19 |
| maven | maven | 3 | 2 | 1 | 1 |
| maven | jaguar1 | 3 | 0 | 3 | 1 |
| wicket | maven | 4 | 0 | 4 | 21 |
| wicket | jaguar1 | 4 | 0 | 4 | 21 |
| **TOTAL** | maven | 83 | 62 | 21 | 63 |
| **TOTAL** | jaguar1 | 82 | 57 | 25 | 63 |

## Detalhe por projeto

Celulas JFLP: status da execucao mais recente da ferramenta · segundos · testes/falhas. Celulas pipeline: resultado do summary.json.

### accumulo

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_ACCUMULO-1044_9396979b | ok_testes_falhando · 294s · 64t/2f | ok_testes_falhando · 210s · 62t/2f | ok_testes_falhando · 189s · 64t/2f | — | — | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1044_ea2f9856 | desconhecido · 94s · 0t/0f | desconhecido · 58s · 0t/0f | ok_testes_falhando · 176s · 64t/2f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1051_25cf3ccd | desconhecido · 107s · 0t/0f | — | ok_testes_falhando · 167s · 362t/32f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1120_474b2577 | desconhecido · 119s · 0t/0f | — | ok_testes_falhando · 229s · 364t/33f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1183_742960f1 | — | — | plugin_incompativel · 135s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_ACCUMULO-1183_cfbf5999 | — | — | plugin_incompativel · 109s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_ACCUMULO-1190_e29dc4f5 | — | — | plugin_incompativel · 95s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_ACCUMULO-1192_9476b877 | ok_testes_falhando [importado] · 0s · 26t/18f | — | ok_testes_falhando · 165s · 366t/34f (2 exec.) | BUILD FAILURE · 26t/18f · 3 min | FALHOU(exit ) | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1192_c489d866 | — | — | ok_testes_falhando · 293s · 367t/33f | — | — | jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1199_813109d7 | — | — | plugin_incompativel · 162s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_ACCUMULO-1312_d9ab8449 | — | — | ok_testes_falhando · 308s · 434t/80f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_ACCUMULO-1348_6ff92b12 | — | — | desconhecido · 888s · 0t/0f | — | — | — |
| bugs-dot-jar_ACCUMULO-1544_0cf2ff72 | ok_testes_falhando [importado] · 0s · 602t/131f | ok_testes_falhando [importado] · 0s · 602t/131f | — | BUILD SUCCESS · 602t/131f · 13 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_ACCUMULO-1986_adee0f12 | ok_testes_falhando [importado] · 0s · 2t/2f | ok_testes_falhando [importado] · 0s · 2t/2f | — | BUILD FAILURE · 2t/2f · 2 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_ACCUMULO-2713_6138a80f | compilacao_falhou [importado] · 0s · 0t/0f | — | — | BUILD FAILURE · 0t/0f · 1 min | SEM MODULO | — |

### camel

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_CAMEL-3276_205420e2 | projeto_invalido · 96s · 0t/0f | projeto_invalido · 50s · 0t/0f | projeto_invalido · 49s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3281_f7dd2fff | projeto_invalido · 130s · 0t/0f | projeto_invalido · 40s · 0t/0f | projeto_invalido · 157s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3314_4badd9c5 | projeto_invalido · 214s · 0t/0f | — | projeto_invalido · 87s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3388_0919a0f6 | compilacao_falhou · 502s · 0t/0f | — | ok_testes_falhando · 2653s · 3044t/71f (2 exec.) | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_CAMEL-3394_18e1a142 | — | — | ok_testes_falhando · 2465s · 3051t/70f (2 exec.) | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_CAMEL-3395_8433e6db | — | — | checkout_falhou · 4s · — (4 exec.) | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_CAMEL-3428_320545cd | — | — | interrompido · — · — (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3433_e76d23b0 | — | — | interrompido · — · — (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3448_b345dd82 | — | — | interrompido · — · — (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3498_b4606700 | — | — | compilacao_falhou · 716s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3531_41e4b5b9 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | compilacao_falhou · 876s · 0t/0f | BUILD FAILURE · 0t/0f · 4 min | OK (sem control-flow.xml) | jaguar1: JFLP |
| bugs-dot-jar_CAMEL-3535_b56d2962 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3545_050c542e | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3617_02626724 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3690_2a3f3392 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3709_4c37e773 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3727_ff2713d1 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3757_c1b2f2f8 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3760_5225e6e3 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3789_9319e139 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-3791_52106681 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_CAMEL-4509_8e3450f4 | timeout [importado] · 0s · 2099t/6f | — | — | TIMEOUT · 2099t/6f · 38 min | TIMEOUT | — |
| bugs-dot-jar_CAMEL-5683_0c3c7d1b | timeout [importado] · 0s · 3040t/6f | — | — | TIMEOUT · 3040t/6f · 21 min | FALHOU(exit ) | — |
| bugs-dot-jar_CAMEL-6918_5761250c | timeout [importado] · 0s · 3140t/3f | — | — | TIMEOUT · 3140t/3f · 21 min | FALHOU(exit ) | — |

### commons-math

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_MATH-1005_91d280b7 | ok_testes_falhando · 223s · 5035t/2f (4 exec.) | ok_testes_falhando [importado] · 0s · 5035t/2f (3 exec.) | ok_testes_falhando · 453s · 5035t/2f (4 exec.) | BUILD SUCCESS · 5035t/2f | sem resultado jaguar | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1045_a4ffd393 | ok_testes_falhando [importado] · 0s · 5392t/2f | ok_testes_falhando [importado] · 1s · 5392t/2f | ok_testes_falhando · 451s · 5392t/2f (3 exec.) | BUILD SUCCESS · 5392t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1045_c979a6f0 | ok_testes_falhando [importado] · 0s · 5393t/2f | ok_testes_falhando [importado] · 1s · 5393t/2f | ok_testes_falhando · 1055s · 5393t/2f | BUILD SUCCESS · 5393t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1051_bda25b40 | ok_testes_falhando [importado] · 0s · 5400t/2f | ok_testes_falhando [importado] · 0s · 5400t/2f | ok_testes_falhando · 772s · 5400t/2f | BUILD SUCCESS · 5400t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1058_4ebd967c | ok_testes_falhando [importado] · 0s · 5428t/4f | ok_testes_falhando [importado] · 0s · 5428t/4f | ok_testes_falhando · 736s · 5428t/5f | BUILD SUCCESS · 5428t/4f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1065_996c0c16 | ok_testes_falhando [importado] · 0s · 5714t/3f | ok_testes_falhando [importado] · 0s · 5714t/3f | ok_testes_falhando · 746s · 5714t/3f | BUILD SUCCESS · 5714t/3f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1067_aff82362 | ok_testes_falhando [importado] · 0s · 5476t/2f | ok_testes_falhando [importado] · 0s · 5476t/2f | ok_testes_falhando · 513s · 5476t/2f | BUILD SUCCESS · 5476t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1068_b12610d3 | ok_testes_falhando [importado] · 0s · 5477t/2f | ok_testes_falhando [importado] · 0s · 5477t/2f | ok_testes_falhando · 521s · 5477t/2f | BUILD SUCCESS · 5477t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1070_8e5867ed | ok_testes_falhando [importado] · 0s · 5472t/2f | ok_testes_falhando [importado] · 0s · 5472t/2f | ok_testes_falhando · 487s · 5472t/2f | BUILD SUCCESS · 5472t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1080_b285f170 | ok_testes_falhando [importado] · 0s · 5478t/2f | ok_testes_falhando [importado] · 1s · 5478t/2f | ok_testes_falhando · 829s · 5478t/2f | BUILD SUCCESS · 5478t/2f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1088_63d88c74 | ok_testes_falhando [importado] · 0s · 5605t/3f | ok_testes_falhando [importado] · 0s · 5605t/3f | ok_testes_falhando · 716s · 5605t/3f | BUILD SUCCESS · 5605t/3f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1089_e91d0f05 | ok_testes_falhando [importado] · 0s · 5603t/3f | ok_testes_falhando [importado] · 0s · 5603t/3f | ok_testes_falhando · 648s · 5603t/3f | BUILD SUCCESS · 5603t/3f | OK | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MATH-1093_7cfbc0da | ok_testes_falhando [importado] · 0s · 5627t/3f | ok_testes_falhando [importado] · 0s · 5627t/3f | — | BUILD SUCCESS · 5627t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1096_19c1c3bb | ok_testes_falhando [importado] · 0s · 5671t/4f | ok_testes_falhando [importado] · 0s · 5671t/4f | — | BUILD SUCCESS · 5671t/4f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1096_faf99727 | ok_testes_falhando [importado] · 0s · 5656t/5f | ok_testes_falhando [importado] · 0s · 5656t/5f | — | BUILD SUCCESS · 5656t/5f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1103_a6f96306 | ok_testes_falhando [importado] · 0s · 5909t/7f | ok_testes_falhando [importado] · 0s · 5909t/7f | — | BUILD SUCCESS · 5909t/7f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1106_e2dc384d | ok_testes_falhando [importado] · 0s · 5905t/3f | ok_testes_falhando [importado] · 0s · 5905t/3f | — | BUILD SUCCESS · 5905t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1115_2a6c6409 | ok_testes_falhando [importado] · 0s · 5960t/3f | ok_testes_falhando [importado] · 0s · 5960t/3f | — | BUILD SUCCESS · 5960t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1117_f4c926ea | ok_testes_falhando [importado] · 0s · 5958t/3f | ok_testes_falhando [importado] · 0s · 5958t/3f | — | BUILD SUCCESS · 5958t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1121_5a6ccd58 | ok_testes_falhando [importado] · 0s · 5962t/2f | ok_testes_falhando [importado] · 0s · 5962t/2f | — | BUILD SUCCESS · 5962t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1123_a197ba85 | ok_testes_falhando [importado] · 0s · 5964t/3f | ok_testes_falhando [importado] · 0s · 5964t/3f | — | BUILD SUCCESS · 5964t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1127_ba62c59d | ok_testes_falhando [importado] · 0s · 5966t/2f | ok_testes_falhando [importado] · 0s · 5966t/2f | — | BUILD SUCCESS · 5966t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1129_d4f978dd | ok_testes_falhando [importado] · 0s · 5968t/3f | ok_testes_falhando [importado] · 0s · 5968t/3f | — | BUILD SUCCESS · 5968t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1135_a7363a2a | ok_testes_falhando [importado] · 0s · 6075t/3f | ok_testes_falhando [importado] · 0s · 6075t/3f | — | BUILD SUCCESS · 6075t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1136_cc4ab51e | ok_testes_falhando [importado] · 0s · 6076t/2f | ok_testes_falhando [importado] · 0s · 6076t/2f | — | BUILD SUCCESS · 6076t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1141_2f2a2dda | ok_testes_falhando [importado] · 0s · 6076t/2f | ok_testes_falhando [importado] · 0s · 6076t/2f | — | BUILD SUCCESS · 6076t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1148_4080feff | ok_testes_falhando [importado] · 0s · 6081t/4f | ok_testes_falhando [importado] · 0s · 6081t/4f | — | BUILD SUCCESS · 6081t/4f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1165_596ccd59 | ok_testes_falhando [importado] · 0s · 6180t/2f | ok_testes_falhando [importado] · 0s · 6180t/2f | — | BUILD SUCCESS · 6180t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1203_4aa4c6d3 | ok_testes_falhando [importado] · 0s · 5864t/1f | ok_testes_falhando [importado] · 0s · 5864t/1f | — | BUILD SUCCESS · 5864t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1203_b148046a | ok_testes_falhando [importado] · 0s · 5864t/2f | ok_testes_falhando [importado] · 0s · 5864t/2f | — | BUILD SUCCESS · 5864t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1204_a56d4998 | ok_testes_falhando [importado] · 0s · 6198t/1f | ok_testes_falhando [importado] · 0s · 6198t/1f | — | BUILD SUCCESS · 6198t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1208_ce2badf0 | ok_testes_falhando [importado] · 0s · 5864t/2f | ok_testes_falhando [importado] · 0s · 5864t/2f | — | BUILD SUCCESS · 5864t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1211_a06a1584 | ok_testes_falhando [importado] · 0s · 5865t/1f | ok_testes_falhando [importado] · 0s · 5865t/1f | — | BUILD SUCCESS · 5865t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1226_c44bfe00 | ok_testes_falhando [importado] · 0s · 5821t/1f | ok_testes_falhando [importado] · 0s · 5821t/1f | — | BUILD SUCCESS · 5821t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1230_96eb80ef | ok_testes_falhando [importado] · 0s · 5821t/1f | ok_testes_falhando [importado] · 0s · 5821t/1f | — | BUILD SUCCESS · 5821t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1232_8f35fcb8 | ok_testes_falhando [importado] · 0s · 5822t/1f | ok_testes_falhando [importado] · 0s · 5822t/1f | — | BUILD SUCCESS · 5822t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1241_471e6b07 | ok_testes_falhando [importado] · 0s · 5826t/2f | ok_testes_falhando [importado] · 0s · 5826t/2f | — | BUILD SUCCESS · 5826t/2f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1252_09fe956a | ok_testes_falhando [importado] · 0s · 5834t/1f | ok_testes_falhando [importado] · 0s · 5834t/1f | — | BUILD SUCCESS · 5834t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1256_41f29780 | ok_testes_falhando [importado] · 0s · 5835t/1f | ok_testes_falhando [importado] · 0s · 5835t/1f | — | BUILD SUCCESS · 5835t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1257_03178c8b | ok_testes_falhando [importado] · 0s · 5836t/1f | ok_testes_falhando [importado] · 0s · 5836t/1f | — | BUILD SUCCESS · 5836t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1261_4c4b3e2e | ok_testes_falhando [importado] · 0s · 5839t/1f | ok_testes_falhando [importado] · 0s · 5839t/1f | — | BUILD SUCCESS · 5839t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1269_a94ff90a | ok_testes_falhando [importado] · 0s · 5879t/1f | ok_testes_falhando [importado] · 0s · 5879t/1f | — | BUILD SUCCESS · 5879t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1272_26e878ab | ok_testes_falhando [importado] · 0s · 5860t/1f | ok_testes_falhando [importado] · 0s · 5860t/1f | — | BUILD SUCCESS · 5860t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1277_fb007815 | ok_testes_falhando [importado] · 0s · 5872t/1f | ok_testes_falhando [importado] · 0s · 5872t/1f | — | BUILD SUCCESS · 5872t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1283_9e0c5ad4 | ok_testes_falhando [importado] · 0s · 5877t/1f | ok_testes_falhando [importado] · 0s · 5877t/1f | — | BUILD SUCCESS · 5877t/1f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1297_56434517 | ok_testes_falhando [importado] · 0s · 6018t/3f | ok_testes_falhando [importado] · 0s · 6018t/3f | — | BUILD SUCCESS · 6018t/3f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-1300_1d635088 | ok_testes_falhando [importado] · 0s · 5920t/10f | ok_testes_falhando [importado] · 0s · 5920t/10f | — | BUILD SUCCESS · 5920t/10f | OK | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MATH-286_dbdff075 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-288_38983e82 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-290_b01fcc31 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-293_59a0da9c | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-294_2c8a114f | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-305_ef9b639a | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-309_0596e314 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-318_83f18d52 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-320_b2f3f6db | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-320_c06cc933 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |
| bugs-dot-jar_MATH-326_ce185345 | compilacao_falhou [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD SUCCESS | OK | maven: pipeline · jaguar1: JFLP |

### flink

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_FLINK-1133_02c08456 | ok_testes_falhando · 172s · 456t/1f | ok_testes_falhando · 243s · 439t/1f | ok_testes_falhando · 188s · 459t/1f (3 exec.) | — | — | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_FLINK-1133_27e40205 | ok_testes_falhando · 165s · 455t/1f | — | ok_testes_falhando · 172s · 458t/1f (3 exec.) | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_FLINK-1145_22c370d9 | ok_testes_falhando · 226s · 535t/1f | — | ok_testes_falhando · 217s · 538t/1f (2 exec.) | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_FLINK-1167_259f10c0 | — | — | ok_testes_falhando · 243s · 93t/2f | — | — | jaguar2: JFLP |
| bugs-dot-jar_FLINK-1214_6ecd0f82 | — | — | ok_testes_falhando · 577s · 96t/1f | — | — | jaguar2: JFLP |
| bugs-dot-jar_FLINK-1290_45fb6d82 | ok_testes_falhando [importado] · 0s · 2390t/6f | ok_testes_falhando [importado] · 0s · 2390t/6f | ok_testes_falhando · 358s · 170t/2f | BUILD FAILURE · 2390t/6f · 14 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_FLINK-1311_94c8e3fa | — | — | plugin_incompativel · 93s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_FLINK-1333_63ef8e86 | — | — | plugin_incompativel · 94s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_FLINK-1382_9cd96df7 | — | — | plugin_incompativel · 75s · 0t/0f (2 exec.) | — | — | — |
| bugs-dot-jar_FLINK-1437_fb7ce0e3 | — | — | jaguar_sem_saida · 319s · 741t/5f (2 exec.) | — | — | — |
| bugs-dot-jar_FLINK-1458_91f9bfc7 | — | — | jaguar_sem_saida · 291s · 747t/1f (2 exec.) | — | — | — |
| bugs-dot-jar_FLINK-1471_d033fa8f | — | — | compilacao_falhou · 775s · 0t/0f | — | — | — |
| bugs-dot-jar_FLINK-1686_1f726e48 | timeout [importado] · 0s · 3122t/128f | ok_testes_falhando [importado] · 0s · 3122t/128f | — | TIMEOUT · 3122t/128f · 23 min | OK (sem control-flow.xml) | jaguar1: JFLP |
| bugs-dot-jar_FLINK-2074_6bc6dbec | ok_testes_falhando [importado] · 0s · 3391t/161f | ok_testes_falhando [importado] · 0s · 3391t/161f | — | BUILD FAILURE · 3391t/161f · 36 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_FLINK-2484_d738430c | — | — | — | sem summary.json | sem summary.json | — |

### jackrabbit-oak

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_OAK-1020_83427028 | ok_testes_falhando · 367s · 1353t/4f | — | ok_testes_falhando · 2837s · 1353t/4f | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_OAK-1024_2b5d3afb | desconhecido · 148s · 0t/0f | timeout · 3785s · 1082t/549f | ok_testes_falhando · 582s · 1257t/2f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1024_e39b4d96 | ok_testes_falhando · 369s · 1275t/3f | — | ok_testes_falhando · 261s · 1275t/991f (3 exec.) | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_OAK-1024_ecc5bdfd | — | — | ok_testes_falhando · 594s · 1275t/3f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1035_b2ca8baa | — | — | ok_testes_falhando · 513s · 1269t/3f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1054_0adf3a6e | — | — | ok_testes_falhando · 462s · 1276t/4f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1075_79467350 | — | — | ok_testes_falhando · 571s · 1461t/5f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1076_9238264d | — | — | ok_testes_falhando · 704s · 1836t/4f (2 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1081_4ce4e3c9 | — | — | plugin_incompativel · 861s · 1205t/25f (3 exec.) | — | — | — |
| bugs-dot-jar_OAK-1093_531aca78 | — | — | ok_testes_falhando · 451s · 1363t/1129f (3 exec.) | — | — | jaguar2: JFLP |
| bugs-dot-jar_OAK-1093_d7f0f180 | — | — | plugin_incompativel · 916s · 1226t/42f | — | — | — |
| bugs-dot-jar_OAK-1094_2e20589f | — | — | desconhecido · 529s · 0t/0f | — | — | — |
| bugs-dot-jar_OAK-1173_61c877d8 | ok_testes_falhando [importado] · 0s · 108t/2f | — | — | BUILD FAILURE · 108t/2f · 3 min | FALHOU(exit ) | maven: JFLP |
| bugs-dot-jar_OAK-1668_63070cf9 | timeout [importado] · 0s · 4417t/3f | ok_testes_falhando [importado] · 0s · 4417t/3f | — | TIMEOUT · 4417t/3f · 31 min | OK (sem control-flow.xml) | jaguar1: JFLP |
| bugs-dot-jar_OAK-2021_004db804 | sem_teste_falhando [importado] · 0s · 129t/0f | ok [importado] · 0s · 129t/0f | — | BUILD FAILURE · 129t/0f · 4 min | OK (sem control-flow.xml) | jaguar1: JFLP |
| bugs-dot-jar_OAK-2435_7e250001 | — | — | — | sem summary.json | sem summary.json | — |

### logging-log4j2

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_LOG4J2-1008_0c20bfd8 | plugin_incompativel · 917s · 0t/0f | — | jaguar_sem_saida · 1812s · 749t/9f (4 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-101_c79a743b | ok_testes_falhando · 364s · 114t/13f | — | testes_nao_encontrados · 127s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | maven: JFLP |
| bugs-dot-jar_LOG4J2-1025_a96b455c | ok_testes_falhando · 228s · 55t/9f | — | jaguar_sem_saida · 307s · 55t/9f (3 exec.) | sem summary.json | sem summary.json | maven: JFLP |
| bugs-dot-jar_LOG4J2-102_7f391872 | — | — | testes_nao_encontrados · 167s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1046_11960820 | — | — | jaguar_sem_saida · 1743s · 763t/9f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-104_3b12e13d | — | — | testes_nao_encontrados · 59s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1058_c8fd3c53 | timeout [importado] · 0s · 985t/8f | — | jaguar_sem_saida · 200s · 19t/1f (2 exec.) | TIMEOUT · 985t/8f · 21 min | FALHOU(exit ) | — |
| bugs-dot-jar_LOG4J2-1061_86d8944f | — | — | jaguar_sem_saida · 199s · 20t/1f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1062_4cf831b6 | — | — | jaguar_sem_saida · 195s · 21t/1f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1067_4786a739 | — | — | interrompido · — · — (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1068_e7bbeceb | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1069_e9b628ec | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-107_88641f49 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1099_3f41ff48 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-113_fc3e9d2d | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-114_afcf92eb | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1153_8acedb4e | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1153_9f924f10 | ok_testes_falhando [importado] · 0s · 1700t/10f | ok_testes_falhando [importado] · 0s · 1700t/10f | — | BUILD SUCCESS · 1700t/10f · 21 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_LOG4J2-1251_424068f7 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-127_029e79da | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-1310_c6318b63 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_LOG4J2-210_aeb6fc9d | ok_testes_falhando [importado] · 0s · 408t/40f | ok_testes_falhando [importado] · 0s · 408t/40f | — | BUILD FAILURE · 408t/40f · 24 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_LOG4J2-344_8dead3bb | ok_testes_falhando [importado] · 0s · 847t/15f | — | — | BUILD FAILURE · 847t/15f · 16 min | FALHOU(exit ) | maven: JFLP |

### maven

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_MNG-1205_1bdeeccc | ok_testes_falhando · 53s · 30t/1f (2 exec.) | ok_testes_falhando · 48s · 30t/1f (2 exec.) | ok_testes_falhando · 66s · 30t/1f (2 exec.) | — | — | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MNG-1509_4e955c05 | ok_testes_falhando · 129s · 74t/2f | — | ok_testes_falhando · 95s · 74t/2f | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MNG-1703_b68c84b8 | ok_testes_falhando · 147s · 80t/2f | — | ok_testes_falhando · 158s · 80t/2f | — | — | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MNG-1797_5d99b35c | ok_testes_falhando [importado] · 0s · 167t/1f | ok_testes_falhando [importado] · 0s · 167t/1f | ok_testes_falhando · 142s · 106t/1f | BUILD FAILURE · 167t/1f · 2 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MNG-1856_faa5cf27 | — | — | ok_testes_falhando · 185s · 80t/2f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-1895_24db0eb9 | — | — | ok_testes_falhando · 83s · 31t/1f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-1895_806eaeb0 | — | — | ok_testes_falhando · 58s · 39t/1f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-1999_ad38e46b | — | — | ok_testes_falhando · 128s · 79t/2f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-2174_778f044e | — | — | ok_testes_falhando · 235s · 146t/2f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-2221_cc859f5c | — | — | ok_testes_falhando · 138s · 93t/3f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-2281_f0fcef7e | ok_testes_falhando [importado] · 0s · 570t/3f | ok_testes_falhando [importado] · 0s · 570t/3f | ok_testes_falhando · 118s · 18t/2f | BUILD SUCCESS · 570t/3f · 6 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP · jaguar2: JFLP |
| bugs-dot-jar_MNG-2408_b92af0e4 | — | — | ok_testes_falhando · 129s · 13t/2f | — | — | jaguar2: JFLP |
| bugs-dot-jar_MNG-3616_912a565f | ok_testes_falhando [importado] · 0s · 596t/2f | ok_testes_falhando [importado] · 0s · 596t/2f | — | BUILD SUCCESS · 596t/2f · 4 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_MNG-4565_c6529932 | — | — | — | sem summary.json | sem summary.json | — |

### wicket

| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |
|---|---|---|---|---|---|---|
| bugs-dot-jar_WICKET-128_7e1000dd | ok_testes_falhando · 177s · 485t/67f | jaguar_crash · 436s · 0t/0f | ok_testes_falhando · 203s · 485t/67f (3 exec.) | sem summary.json | sem summary.json | maven: JFLP · jaguar2: JFLP |
| bugs-dot-jar_WICKET-1619_b154d12f | compilacao_falhou · 252s · 0t/0f | — | compilacao_falhou · 90s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-1677_01a3dd66 | compilacao_falhou · 185s · 0t/0f | — | compilacao_falhou · 136s · 0t/0f (3 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-16_3431e60d | — | — | ok_testes_falhando · 201s · 475t/63f (2 exec.) | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_WICKET-16_6c5083b4 | — | — | compilacao_falhou · 76s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-1718_bb7f9cf5 | — | — | ok_testes_falhando · 1216s · 1791t/2f | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_WICKET-172_99e22ce4 | — | — | ok_testes_falhando · 157s · 484t/62f (2 exec.) | sem summary.json | sem summary.json | jaguar2: JFLP |
| bugs-dot-jar_WICKET-1886_5226978a | — | — | compilacao_falhou · 106s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-1897_8ee095bf | — | — | compilacao_falhou · 83s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-1931_986848f7 | — | — | compilacao_falhou · 119s · 0t/0f (2 exec.) | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2033_420ac965 | — | — | compilacao_falhou · 335s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2057_e2d88568 | — | — | compilacao_falhou · 377s · 0t/0f | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2060_0578d6ee | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2065_9da430fb | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2079_ceac38b1 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-208_b224bad8 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2172_ea4a3f8a | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2181_d79d0192 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2202_24ac1a35 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2261_089303f4 | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2281_6e0b40bc | — | — | — | sem summary.json | sem summary.json | — |
| bugs-dot-jar_WICKET-2334_96330447 | compilacao_falhou [importado] · 0s · 0t/0f | — | — | BUILD FAILURE · 0t/0f · 3 min | SEM MODULO | — |
| bugs-dot-jar_WICKET-3539_a4459ef4 | sem_teste_falhando [importado] · 0s · 19t/0f | ok [importado] · 0s · 19t/0f | — | BUILD FAILURE · 19t/0f · 4 min | OK (sem control-flow.xml) | jaguar1: JFLP |
| bugs-dot-jar_WICKET-4070_d450acb0 | ok_testes_falhando [importado] · 0s · 1450t/1f | ok_testes_falhando [importado] · 0s · 1450t/1f | — | BUILD FAILURE · 1450t/1f · 10 min | OK (sem control-flow.xml) | maven: JFLP · jaguar1: JFLP |
| bugs-dot-jar_WICKET-4494_35843c19 | dependencia_nao_resolvida [importado] · 0s · 0t/0f | ok [importado] · 0s · 0t/0f | — | BUILD FAILURE · 0t/0f · 2 min | OK (sem control-flow.xml) | jaguar1: JFLP |

## Avisos e itens ignorados

- JFLP: nome de pasta irregular normalizado: bugs-dot-jar_CAMEL-3395_8433e6db) -> bugs-dot-jar_CAMEL-3395_8433e6db (bugsjar/camel/bugs-dot-jar_CAMEL-3395_8433e6db)/20261031-143235-jaguar2)
- JFLP: nome de pasta irregular normalizado: bugs-dot-jar_CAMEL-3395_8433e6db) -> bugs-dot-jar_CAMEL-3395_8433e6db (bugsjar/camel/bugs-dot-jar_CAMEL-3395_8433e6db)/20261104-230743-jaguar2)
- pipeline: pasta ignorada (nao e um bug): E:/Documentos/GitHub/bugs-dot-jar/relatorios_cobertura\commons-math\origin

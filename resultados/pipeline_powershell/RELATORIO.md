# Relatorio Maven x Jaguar x repositorio (bugs.jar)

Gerado em 2026-10-29T16:36:47. Bugs analisados: 122

## Resumo por projeto

| Projeto | Bugs | Maven OK | Maven falhou | Timeout | Jaguar OK | Jaguar sem build |
|---|---|---|---|---|---|---|
| camel | 21 | 0 | 18 | 0 | 0 | 21 |
| commons-math | 59 | 58 | 1 | 0 | 57 | 0 |
| logging-log4j2 | 21 | 8 | 13 | 0 | 0 | 21 |
| wicket | 21 | 0 | 21 | 0 | 0 | 21 |

## Jaguar: posicao da primeira linha de classe alterada pelo patch (57 bugs)

- Top-1: 32 | Top-5: 38 | Top-10: 43 | Top-100: 53
- Mediana: 1

| Bug | Rank | Linhas ranqueadas | Maven | Testes Maven | Testes repo |
|---|---|---|---|---|---|
| MATH-1045_a4ffd393 | 1 | 39614 | BUILD SUCCESS | Tests run: 5392, Failures: 2, Errors: 0, Skipped: 49 | Tests run: 5392, Failures: 1, Errors: 0, Skipped: 49 |
| MATH-1045_c979a6f0 | 1 | 39619 | BUILD SUCCESS | Tests run: 5393, Failures: 2, Errors: 0, Skipped: 49 | Tests run: 5393, Failures: 1, Errors: 0, Skipped: 49 |
| MATH-1051_bda25b40 | 1 | 39632 | BUILD SUCCESS | Tests run: 5400, Failures: 2, Errors: 0, Skipped: 49 | Tests run: 5400, Failures: 1, Errors: 0, Skipped: 49 |
| MATH-1058_4ebd967c | 1 | 39713 | BUILD SUCCESS | Tests run: 5428, Failures: 4, Errors: 0, Skipped: 49 | Tests run: 5428, Failures: 3, Errors: 0, Skipped: 49 |
| MATH-1065_996c0c16 | 1 | 41681 | BUILD SUCCESS | Tests run: 5714, Failures: 3, Errors: 0, Skipped: 51 | Tests run: 5714, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1067_aff82362 | 34 | 39777 | BUILD SUCCESS | Tests run: 5476, Failures: 2, Errors: 0, Skipped: 51 | Tests run: 5476, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1068_b12610d3 | 1 | 39777 | BUILD SUCCESS | Tests run: 5477, Failures: 2, Errors: 0, Skipped: 51 | Tests run: 5477, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1070_8e5867ed | 1 | 39780 | BUILD SUCCESS | Tests run: 5472, Failures: 2, Errors: 0, Skipped: 51 | Tests run: 5472, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1080_b285f170 | 204 | 39799 | BUILD SUCCESS | Tests run: 5478, Failures: 2, Errors: 0, Skipped: 51 | Tests run: 5478, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1088_63d88c74 | 14 | 40997 | BUILD SUCCESS | Tests run: 5605, Failures: 3, Errors: 0, Skipped: 51 | Tests run: 5605, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1089_e91d0f05 | 1 | 40997 | BUILD SUCCESS | Tests run: 5603, Failures: 3, Errors: 0, Skipped: 51 | Tests run: 5603, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1093_7cfbc0da | 2 | 41197 | BUILD SUCCESS | Tests run: 5627, Failures: 3, Errors: 0, Skipped: 51 | Tests run: 5627, Failures: 1, Errors: 0, Skipped: 51 |
| MATH-1096_19c1c3bb | 3 | 41554 | BUILD SUCCESS | Tests run: 5671, Failures: 3, Errors: 1, Skipped: 51 | Tests run: 5671, Failures: 1, Errors: 1, Skipped: 51 |
| MATH-1096_faf99727 | 13 | 41461 | BUILD SUCCESS | Tests run: 5656, Failures: 3, Errors: 2, Skipped: 54 | Tests run: 5656, Failures: 0, Errors: 2, Skipped: 54 |
| MATH-1103_a6f96306 | 64 | 42027 | BUILD SUCCESS | Tests run: 5909, Failures: 7, Errors: 0, Skipped: 37 | Tests run: 5909, Failures: 5, Errors: 0, Skipped: 37 |
| MATH-1106_e2dc384d | 7 | 42024 | BUILD SUCCESS | Tests run: 5905, Failures: 3, Errors: 0, Skipped: 37 | Tests run: 5905, Failures: 1, Errors: 0, Skipped: 37 |
| MATH-1115_2a6c6409 | 12 | 42182 | BUILD SUCCESS | Tests run: 5960, Failures: 2, Errors: 1, Skipped: 37 | Tests run: 5960, Failures: 0, Errors: 1, Skipped: 37 |
| MATH-1117_f4c926ea | 14 | 42177 | BUILD SUCCESS | Tests run: 5958, Failures: 2, Errors: 1, Skipped: 37 | Tests run: 5958, Failures: 0, Errors: 1, Skipped: 37 |
| MATH-1121_5a6ccd58 | 7 | 42194 | BUILD SUCCESS | Tests run: 5962, Failures: 2, Errors: 0, Skipped: 37 | Tests run: 5962, Failures: 1, Errors: 0, Skipped: 37 |
| MATH-1123_a197ba85 | 180 | 42193 | BUILD SUCCESS | Tests run: 5964, Failures: 1, Errors: 2, Skipped: 37 | Tests run: 5964, Failures: 0, Errors: 2, Skipped: 37 |
| MATH-1127_ba62c59d | 5 | 42203 | BUILD SUCCESS | Tests run: 5966, Failures: 2, Errors: 0, Skipped: 37 | Tests run: 5966, Failures: 1, Errors: 0, Skipped: 37 |
| MATH-1129_d4f978dd | 100 | 42223 | BUILD SUCCESS | Tests run: 5968, Failures: 3, Errors: 0, Skipped: 37 | Tests run: 5968, Failures: 2, Errors: 0, Skipped: 37 |
| MATH-1135_a7363a2a | 7 | 42642 | BUILD SUCCESS | Tests run: 6075, Failures: 1, Errors: 2, Skipped: 37 | Tests run: 6075, Failures: 0, Errors: 2, Skipped: 37 |
| MATH-1136_cc4ab51e | 1 | 42643 | BUILD SUCCESS | Tests run: 6076, Failures: 2, Errors: 0, Skipped: 37 | Tests run: 6076, Failures: 1, Errors: 0, Skipped: 37 |
| MATH-1141_2f2a2dda | 1 | 42721 | BUILD SUCCESS | Tests run: 6076, Failures: 1, Errors: 1, Skipped: 37 | Tests run: 6076, Failures: 0, Errors: 1, Skipped: 37 |
| MATH-1148_4080feff | 1 | 42706 | BUILD SUCCESS | Tests run: 6081, Failures: 2, Errors: 2, Skipped: 37 | Tests run: 6081, Failures: 1, Errors: 2, Skipped: 37 |
| MATH-1165_596ccd59 | 1 | 43004 | BUILD SUCCESS | Tests run: 6180, Failures: 1, Errors: 1, Skipped: 37 | Tests run: 6167, Failures: 0, Errors: 1, Skipped: 37 |
| MATH-1203_4aa4c6d3 | 2 | 38604 | BUILD SUCCESS | Tests run: 5864, Failures: 0, Errors: 1, Skipped: 30 | Tests run: 5851, Failures: 1, Errors: 1, Skipped: 30 |
| MATH-1203_b148046a | 1 | 38603 | BUILD SUCCESS | Tests run: 5864, Failures: 2, Errors: 0, Skipped: 30 | Tests run: 5851, Failures: 2, Errors: 0, Skipped: 30 |
| MATH-1204_a56d4998 | 1 | 43171 | BUILD SUCCESS | Tests run: 6198, Failures: 0, Errors: 1, Skipped: 38 | Tests run: 6185, Failures: 0, Errors: 1, Skipped: 38 |
| MATH-1208_ce2badf0 | 1 | 38608 | BUILD SUCCESS | Tests run: 5864, Failures: 2, Errors: 0, Skipped: 30 | Tests run: 5851, Failures: 2, Errors: 0, Skipped: 30 |
| MATH-1211_a06a1584 | 1 | 38605 | BUILD SUCCESS | Tests run: 5865, Failures: 1, Errors: 0, Skipped: 30 | Tests run: 5852, Failures: 1, Errors: 0, Skipped: 30 |
| MATH-1226_c44bfe00 | 6 | 38163 | BUILD SUCCESS | Tests run: 5821, Failures: 0, Errors: 1, Skipped: 31 | Tests run: 5808, Failures: 0, Errors: 1, Skipped: 31 |
| MATH-1230_96eb80ef | 2 | 38163 | BUILD SUCCESS | Tests run: 5821, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5808, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1232_8f35fcb8 | 1 | 38172 | BUILD SUCCESS | Tests run: 5822, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5809, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1241_471e6b07 | 1 | 38170 | BUILD SUCCESS | Tests run: 5826, Failures: 0, Errors: 2, Skipped: 31 | Tests run: 5813, Failures: 0, Errors: 2, Skipped: 31 |
| MATH-1252_09fe956a | 1 | 38369 | BUILD SUCCESS | Tests run: 5834, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5821, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1256_41f29780 | 1 | 38369 | BUILD SUCCESS | Tests run: 5835, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5822, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1257_03178c8b | 1 | 38375 | BUILD SUCCESS | Tests run: 5836, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5823, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1261_4c4b3e2e | 1 | 38384 | BUILD SUCCESS | Tests run: 5839, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5826, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1269_a94ff90a | 211 | 38470 | BUILD SUCCESS | Tests run: 5879, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5866, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1272_26e878ab | 215 | 38391 | BUILD SUCCESS | Tests run: 5860, Failures: 0, Errors: 1, Skipped: 31 | Tests run: 5847, Failures: 0, Errors: 1, Skipped: 31 |
| MATH-1277_fb007815 | 1 | 38448 | BUILD SUCCESS | Tests run: 5872, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5859, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1283_9e0c5ad4 | 1 | 38468 | BUILD SUCCESS | Tests run: 5877, Failures: 1, Errors: 0, Skipped: 31 | Tests run: 5864, Failures: 1, Errors: 0, Skipped: 31 |
| MATH-1297_56434517 | 1 | 38851 | BUILD SUCCESS | Tests run: 6018, Failures: 2, Errors: 1, Skipped: 43 | Tests run: 6005, Failures: 2, Errors: 1, Skipped: 43 |
| MATH-1300_1d635088 | 1 | 38580 | BUILD SUCCESS | Tests run: 5920, Failures: 10, Errors: 0, Skipped: 42 | Tests run: 5907, Failures: 10, Errors: 0, Skipped: 42 |
| MATH-286_dbdff075 | 24 | 57196 | BUILD SUCCESS | n/a | Tests run: 2040, Failures: 1, Errors: 0, Skipped: 0 |
| MATH-288_38983e82 | 5 | 57199 | BUILD SUCCESS | n/a | Tests run: 2041, Failures: 1, Errors: 0, Skipped: 0 |
| MATH-290_b01fcc31 | 1 | 57205 | BUILD SUCCESS | n/a | Tests run: 2042, Failures: 0, Errors: 1, Skipped: 0 |
| MATH-293_59a0da9c | 7 | 57280 | BUILD SUCCESS | n/a | Tests run: 2068, Failures: 0, Errors: 1, Skipped: 0 |
| MATH-294_2c8a114f | 1 | 57415 | BUILD SUCCESS | n/a | Tests run: 2081, Failures: 0, Errors: 3, Skipped: 0 |
| MATH-305_ef9b639a | 50 | 57614 | BUILD SUCCESS | n/a | Tests run: 2091, Failures: 0, Errors: 1, Skipped: 0 |
| MATH-309_0596e314 | 1 | 57572 | BUILD SUCCESS | n/a | Tests run: 2085, Failures: 3, Errors: 0, Skipped: 0 |
| MATH-318_83f18d52 | 1 | 57611 | BUILD SUCCESS | n/a | Tests run: 2087, Failures: 1, Errors: 0, Skipped: 0 |
| MATH-320_b2f3f6db | 1 | 57746 | BUILD SUCCESS | n/a | Tests run: 2125, Failures: 2, Errors: 0, Skipped: 0 |
| MATH-320_c06cc933 | 42 | 57758 | BUILD SUCCESS | n/a | Tests run: 2124, Failures: 2, Errors: 1, Skipped: 0 |
| MATH-326_ce185345 | 1 | 57429 | BUILD SUCCESS | n/a | Tests run: 2119, Failures: 2, Errors: 0, Skipped: 0 |

## Builds Maven que falharam

| Projeto | Bug | Causa provavel |
|---|---|---|
| camel | CAMEL-3276_205420e2 | [ERROR] [ERROR] Some problems were encountered while processing the POMs: |
| camel | CAMEL-3281_f7dd2fff | [ERROR] [ERROR] Some problems were encountered while processing the POMs: |
| camel | CAMEL-3314_4badd9c5 | [ERROR] [ERROR] Some problems were encountered while processing the POMs: |
| camel | CAMEL-3388_0919a0f6 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3394_18e1a142 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3395_8433e6db | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3428_320545cd | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3433_e76d23b0 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3448_b345dd82 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3498_b4606700 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3531_41e4b5b9 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3535_b56d2962 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3545_050c542e | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3617_02626724 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3690_2a3f3392 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3709_4c37e773 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3727_ff2713d1 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3757_c1b2f2f8 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3760_5225e6e3 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3789_9319e139 | [ERROR] COMPILATION ERROR :  |
| camel | CAMEL-3791_52106681 | [ERROR] COMPILATION ERROR :  |
| commons-math | MATH-1005_91d280b7 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1025_a96b455c | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1046_11960820 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1058_c8fd3c53 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1061_86d8944f | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1062_4cf831b6 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1067_4786a739 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1068_e7bbeceb | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1069_e9b628ec | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1099_3f41ff48 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1153_8acedb4e | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1153_9f924f10 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-1251_424068f7 | [ERROR] There are test failures. |
| logging-log4j2 | LOG4J2-127_029e79da | [ERROR] There are test failures. |
| wicket | WICKET-128_7e1000dd | [ERROR] The goal you specified requires a project to execute but there is no POM in this directory (E:\Documentos\GitHub |
| wicket | WICKET-16_3431e60d | [ERROR] The goal you specified requires a project to execute but there is no POM in this directory (E:\Documentos\GitHub |
| wicket | WICKET-16_6c5083b4 | [ERROR] The goal you specified requires a project to execute but there is no POM in this directory (E:\Documentos\GitHub |
| wicket | WICKET-1619_b154d12f | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-1677_01a3dd66 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-1718_bb7f9cf5 | [ERROR] There are test failures. |
| wicket | WICKET-172_99e22ce4 | [ERROR] The goal you specified requires a project to execute but there is no POM in this directory (E:\Documentos\GitHub |
| wicket | WICKET-1886_5226978a | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-1897_8ee095bf | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-1931_986848f7 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2033_420ac965 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2057_e2d88568 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2060_0578d6ee | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2065_9da430fb | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2079_ceac38b1 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-208_b224bad8 | [ERROR] The goal you specified requires a project to execute but there is no POM in this directory (E:\Documentos\GitHub |
| wicket | WICKET-2172_ea4a3f8a | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2181_d79d0192 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2202_24ac1a35 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2261_089303f4 | [ERROR] COMPILATION ERROR :  |
| wicket | WICKET-2281_6e0b40bc | [ERROR] COMPILATION ERROR :  |

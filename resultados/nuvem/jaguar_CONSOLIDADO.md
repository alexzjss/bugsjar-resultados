# Rodada Jaguar: consolidado (Jaguar 2 + Jaguar 1 sobre Bugs.jar)

Gerado a partir das branches `jaguar-j*`, `jaguar-k*`, `jaguar-r*` e `jaguar-s*`, em 21/11/2026. Dados completos ficam nas branches de origem; aqui está a visão consolidada. Arquivo por bug: `jaguar_consolidado.csv`.

## Totais
- Bugs no lote: **1071**; com as três etapas ok: **790** (73%); nunca rodaram: **31**.

## Por projeto
| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os três ok | nunca rodou |
|---|---|---|---|---|---|---|
| camel | 123 | 113 | 113 | 113 | 113 | 10 |
| jackrabbit-oak | 229 | 212 | 174 | 213 | 174 | 7 |
| flink | 69 | 69 | 24 | 69 | 24 | 0 |
| accumulo | 95 | 77 | 49 | 57 | 28 | 1 |
| logging-log4j2 | 81 | 52 | 11 | 52 | 11 | 3 |
| wicket | 279 | 248 | 248 | 248 | 248 | 7 |
| commons-math | 147 | 144 | 144 | 144 | 144 | 3 |
| maven | 48 | 48 | 48 | 48 | 48 | 0 |

## Status (maven / jaguar2 / jaguar1)
| status | bugs |
|---|---|
| ok / ok / ok | 790 |
| ok / sem_saida / ok | 152 |
| falha_build / falha_build / sem_classes | 38 |
| timeout / timeout / sem_saida_rc1 | 35 |
| ok / ok / timeout | 21 |
| falha_build / sem_saida / sem_saida_rc1 | 2 |
| falha_build / sem_saida / ok | 1 |
| timeout / timeout / ok | 1 |

## Comparação com o Maven puro (testes falhando)
- Bugs comparáveis (têm referência Maven puro): **775**. Iguais: **372**; a frente tem mais falhas: **287**; tem menos: **116**. Mediana da diferença: **0**.
- Só os que deram maven e jaguar2 ok (597): iguais **310**, mediana **0**.
- Como o prompt avisa, a rodada usa o agente do JaCoCo e uma JVM só, então diferenças são esperadas; a diferença de contagem não mostra erro sozinha. Investigar caso a caso antes de usar como resultado.
- Sem referência Maven puro: **265** bugs.

## Nunca rodaram (31)
- camel bugs-dot-jar_CAMEL-5154_a8586a69 (j05)
- camel bugs-dot-jar_CAMEL-4211_4efddb3f (j05)
- camel bugs-dot-jar_CAMEL-7767_eab06182 (j05)
- camel bugs-dot-jar_CAMEL-7478_69b00a31 (j05)
- camel bugs-dot-jar_CAMEL-8053_cac72b14 (j05)
- jackrabbit-oak bugs-dot-jar_OAK-2649_72d24f4b (j05)
- accumulo bugs-dot-jar_ACCUMULO-4113_27300d81 (j05)
- jackrabbit-oak bugs-dot-jar_OAK-3377_00b9bc52 (j05)
- jackrabbit-oak bugs-dot-jar_OAK-2062_5c4589bd (j05)
- jackrabbit-oak bugs-dot-jar_OAK-1894_35562cce (j05)
- logging-log4j2 bugs-dot-jar_LOG4J2-268_8faf7f77 (j05)
- jackrabbit-oak bugs-dot-jar_OAK-1348_bc7b7e8c (j05)
- commons-math bugs-dot-jar_MATH-738_f64b6a90 (j05)
- commons-math bugs-dot-jar_MATH-835_63a48705 (j05)
- wicket bugs-dot-jar_WICKET-3764_48454f4d (j05)
- wicket bugs-dot-jar_WICKET-5019_917dd2b5 (j05)
- wicket bugs-dot-jar_WICKET-4610_b19a3d69 (j05)
- commons-math bugs-dot-jar_MATH-377_c640932d (j05)
- camel bugs-dot-jar_CAMEL-6779_f412d744 (j10)
- camel bugs-dot-jar_CAMEL-9480_0ead2cac (j10)
- camel bugs-dot-jar_CAMEL-7213_336663c9 (j10)
- camel bugs-dot-jar_CAMEL-7611_e30f1c53 (j10)
- camel bugs-dot-jar_CAMEL-8106_39ccf5d6 (j10)
- jackrabbit-oak bugs-dot-jar_OAK-2465_60186813 (j10)
- logging-log4j2 bugs-dot-jar_LOG4J2-1069_e9b628ec (j10)
- jackrabbit-oak bugs-dot-jar_OAK-1178_f2bb1a17 (j10)
- logging-log4j2 bugs-dot-jar_LOG4J2-447_0343e9c7 (j10)
- wicket bugs-dot-jar_WICKET-5964_86066852 (j10)
- wicket bugs-dot-jar_WICKET-5398_19e7c1cd (j10)
- wicket bugs-dot-jar_WICKET-5071_6e794ad0 (j10)
- wicket bugs-dot-jar_WICKET-3297_71499e17 (j10)

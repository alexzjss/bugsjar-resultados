Tarefa: rodar Maven em um lote de 191 bugs do benchmark Bugs.jar e me entregar os resultados. Trabalhe de forma autônoma até terminar; não peça confirmação.

CONTEXTO
Cada bug é uma branch no repositório do projeto em https://github.com/bugs-dot-jar/<projeto> (ex.: https://github.com/bugs-dot-jar/commons-math, branch bugs-dot-jar_MATH-723_1352a70f). Em um piloto anterior, 6 bugs rodaram bem neste ambiente com: JDK 8 (apt-get update && apt-get install -y openjdk-8-jdk-headless), Maven 3.9.x, 4 vCPUs, `git clone --depth 1 --branch <bug>`. O download direto do Adoptium é bloqueado pelo proxy.

COMO RODAR CADA BUG
1. `git clone --depth 1 --branch <bug> https://github.com/bugs-dot-jar/<projeto>.git /tmp/w/<bug>`.
2. Se o módulo for `.`, rode `mvn test` na raiz. Senão, rode `mvn test -pl <módulo> -am -DfailIfNoTests=false`. Sempre com `-Dmaven.test.failure.ignore=true -Drat.skip=true -B -Dmaven.repo.local=/tmp/m2`. Use um repositório .m2 único e compartilhado.
3. Defina um timeout de 25 min por bug; se estourar, registre `timeout` e siga.
4. Registre uma linha por bug em `/tmp/resultados_nuvem.csv` (separador `;`): projeto;bug;status(ok|falha_build|timeout);testes;falhas;erros;puladas;segundos;primeira_linha_de_erro. Status `ok` = o build passou e os testes do módulo rodaram.
5. Compare com `.bugs-dot-jar/test-results.txt` do bug (é o log do Maven da referência): coloque `ref_bate=sim/nao` conforme a linha final de "Tests run" bater ou não com a sua.
6. Apague o clone do bug depois de registrar (`rm -rf`), para não encher o disco. Guarde só o CSV e, para falhas, as últimas 40 linhas do log em `/tmp/logs/<bug>.txt`.

PARALELISMO
Rode 4 bugs ao mesmo tempo: use `xargs -P 4` ou `parallel -j 4`, cada um com seu clone e `MAVEN_OPTS=-Xmx2g`. Antes, rode `nproc` e `free -g`: se a máquina tiver mais CPUs, use um worker por CPU, desde que haja pelo menos 3 GB de RAM livre por worker. Se aparecer OOM ou timeouts em série, reduza em 1 e registre isso. Escreva um script bash `/tmp/rodar_lote.sh`, rode-o em segundo plano com nohup e verifique o progresso a cada poucos minutos. Se um bug for pesado, aceite que ele atrase os demais.

MEDIÇÃO
Registre no começo: nproc, RAM (`free -g`), versões do java e do mvn. No fim: tempo total de relógio do lote, bugs por hora e média de segundos por bug por projeto.

REGRAS
Não altere os repositórios bugs-dot-jar/*; o único push permitido é o da entrega acima. Se uma falha for de ambiente (rede, apt, disco), tente resolver uma vez; se não resolver, registre e siga com os próximos bugs. Não pare por causa de um bug individual.

ENTREGA POR GIT (principal)
Esta sessão está ligada ao repositório privado alexzjss/bugsjar-resultados, que é o único onde você pode dar push. Crie a branch `lote1` e, a cada ~20 bugs concluídos, faça commit e `git push origin lote1` de `resultados_nuvem.csv` e `logs/<bug>.txt` (só os de bugs que não forem `ok` ou que tenham `ref_bate=nao`). No fim, faça o push final e adicione um `RESUMO.md` com as tabelas pedidas. Os clones dos bugs ficam em /tmp/w, fora desse repositório. Nunca faça push nos repositórios bugs-dot-jar/*.

DADOS COMPLETOS (reserva, obrigatório)
O ambiente é descartável. Se o push falhar, o que não estiver na mensagem se perde. Por isso:
- Grave cada linha do CSV assim que o bug terminar (append), nunca só no fim.
- A cada ~40 bugs concluídos, envie uma mensagem de progresso com as linhas novas do CSV coladas completas.
- Na entrega final, cole o CSV INTEIRO, sem resumir, sem "..." e sem omitir linhas; se não couber em uma mensagem, divida em várias mensagens consecutivas numeradas (1/N, 2/N...). Inclua as 40 últimas linhas de log de todo bug que não for `ok` ou que tenha `ref_bate=nao`.
- Se o lote não terminar (limite de tempo/contexto), entregue o que já foi feito, completo, e liste os bugs não executados.

ENTREGA FINAL (na sua última mensagem)
1. Tabela por projeto: bugs, ok, falha_build, timeout, ref_bate=sim, média de segundos, horas totais.
2. Tempo total de relógio do lote e bugs por hora.
3. O CSV completo `/tmp/resultados_nuvem.csv` colado inteiro em um bloco de código.
4. Lista dos bugs com falha_build e a causa em uma linha cada.
5. Dois parágrafos: a nuvem compensa em relação ao meu PC (estimativa local, 2 workers: 3,5 a 6 h para este lote, a partir de poucas amostras: ~50-80 s por bug)? O que atrapalhou?

LISTA (projeto bug módulo):
commons-math bugs-dot-jar_MATH-327_262fe4c0 .
commons-math bugs-dot-jar_MATH-329_6dd3724b .
commons-math bugs-dot-jar_MATH-338_8dd22390 .
commons-math bugs-dot-jar_MATH-343_f6dd42b4 .
commons-math bugs-dot-jar_MATH-344_a0b4b4b7 .
commons-math bugs-dot-jar_MATH-349_4cc9a49d .
commons-math bugs-dot-jar_MATH-358_061f5017 .
commons-math bugs-dot-jar_MATH-367_3a15d8ce .
commons-math bugs-dot-jar_MATH-369_f4a4464b .
commons-math bugs-dot-jar_MATH-370_495f04bc .
commons-math bugs-dot-jar_MATH-371_bb005b56 .
commons-math bugs-dot-jar_MATH-373_bfe4623c .
commons-math bugs-dot-jar_MATH-377_c640932d .
commons-math bugs-dot-jar_MATH-393_d4b02f6a .
commons-math bugs-dot-jar_MATH-395_962315ba .
commons-math bugs-dot-jar_MATH-405_784e4f69 .
commons-math bugs-dot-jar_MATH-413_51aa6e6c .
commons-math bugs-dot-jar_MATH-414_5fe9b36c .
commons-math bugs-dot-jar_MATH-434_133cbc2d .
commons-math bugs-dot-jar_MATH-471_a4b1948b .
commons-math bugs-dot-jar_MATH-482_6d6649ef .
commons-math bugs-dot-jar_MATH-519_26a61077 .
commons-math bugs-dot-jar_MATH-546_b6bf8f41 .
commons-math bugs-dot-jar_MATH-554_fbbb96eb .
commons-math bugs-dot-jar_MATH-555_328513f3 .
commons-math bugs-dot-jar_MATH-559_fc409e88 .
commons-math bugs-dot-jar_MATH-618_2123f780 .
commons-math bugs-dot-jar_MATH-631_334c01e6 .
commons-math bugs-dot-jar_MATH-631_c0b49542 .
commons-math bugs-dot-jar_MATH-631_ebc61de9 .
commons-math bugs-dot-jar_MATH-639_8b418000 .
commons-math bugs-dot-jar_MATH-640_98556fed .
commons-math bugs-dot-jar_MATH-657_32b0f733 .
commons-math bugs-dot-jar_MATH-657_97b440fc .
commons-math bugs-dot-jar_MATH-679_5e638976 .
commons-math bugs-dot-jar_MATH-691_118f0cc0 .
commons-math bugs-dot-jar_MATH-695_7980a242 .
commons-math bugs-dot-jar_MATH-699_b2e24119 .
commons-math bugs-dot-jar_MATH-704_3f645310 .
commons-math bugs-dot-jar_MATH-705_645d642b .
commons-math bugs-dot-jar_MATH-713_f656676e .
commons-math bugs-dot-jar_MATH-716_faa77857 .
commons-math bugs-dot-jar_MATH-718_3a08bfa6 .
commons-math bugs-dot-jar_MATH-722_95d15eff .
commons-math bugs-dot-jar_MATH-724_9c8bb934 .
commons-math bugs-dot-jar_MATH-727_69273dca .
commons-math bugs-dot-jar_MATH-727_d2777388 .
commons-math bugs-dot-jar_MATH-738_f64b6a90 .
commons-math bugs-dot-jar_MATH-744_8a83581e .
commons-math bugs-dot-jar_MATH-757_76b7413d .
commons-math bugs-dot-jar_MATH-776_b9ca51f0 .
commons-math bugs-dot-jar_MATH-778_5b9302d5 .
commons-math bugs-dot-jar_MATH-779_ebadb558 .
commons-math bugs-dot-jar_MATH-780_dd6cefb0 .
commons-math bugs-dot-jar_MATH-781_3c4cb189 .
commons-math bugs-dot-jar_MATH-789_621bbb8f .
commons-math bugs-dot-jar_MATH-801_118e94b5 .
commons-math bugs-dot-jar_MATH-812_607c9ec6 .
commons-math bugs-dot-jar_MATH-812_6eb46555 .
commons-math bugs-dot-jar_MATH-828_a49e443c .
commons-math bugs-dot-jar_MATH-835_63a48705 .
commons-math bugs-dot-jar_MATH-836_d7c0f27e .
commons-math bugs-dot-jar_MATH-844_7994d3ee .
commons-math bugs-dot-jar_MATH-848_ad252a8c .
commons-math bugs-dot-jar_MATH-855_350f726c .
commons-math bugs-dot-jar_MATH-855_ac597cc1 .
commons-math bugs-dot-jar_MATH-859_66dece12 .
commons-math bugs-dot-jar_MATH-864_abe53a53 .
commons-math bugs-dot-jar_MATH-865_b55e0206 .
commons-math bugs-dot-jar_MATH-867_bfbb156d .
commons-math bugs-dot-jar_MATH-880_2a9cbbab .
commons-math bugs-dot-jar_MATH-891_2b852d79 .
commons-math bugs-dot-jar_MATH-899_ce126bdb .
commons-math bugs-dot-jar_MATH-904_6844aba9 .
commons-math bugs-dot-jar_MATH-924_2836a6f9 .
commons-math bugs-dot-jar_MATH-924_b07ecae3 .
commons-math bugs-dot-jar_MATH-927_185e3033 .
commons-math bugs-dot-jar_MATH-929_cedf0d27 .
commons-math bugs-dot-jar_MATH-934_724795b5 .
commons-math bugs-dot-jar_MATH-935_48dde378 .
commons-math bugs-dot-jar_MATH-938_73605560 .
commons-math bugs-dot-jar_MATH-939_49444ee6 .
commons-math bugs-dot-jar_MATH-942_0d057fc6 .
commons-math bugs-dot-jar_MATH-949_f83bbc1d .
commons-math bugs-dot-jar_MATH-950_424cbd20 .
commons-math bugs-dot-jar_MATH-957_9aabf587 .
commons-math bugs-dot-jar_MATH-988_d270055e .
commons-math bugs-dot-jar_MATH-996_86545dab .
flink bugs-dot-jar_FLINK-1167_259f10c0 flink-compiler
flink bugs-dot-jar_FLINK-1214_6ecd0f82 flink-compiler
flink bugs-dot-jar_FLINK-1311_94c8e3fa flink-compiler
flink bugs-dot-jar_FLINK-1333_63ef8e86 flink-java
flink bugs-dot-jar_FLINK-1382_9cd96df7 flink-java
flink bugs-dot-jar_FLINK-1437_fb7ce0e3 flink-java
flink bugs-dot-jar_FLINK-1458_91f9bfc7 flink-java
flink bugs-dot-jar_FLINK-1471_d033fa8f flink-java
flink bugs-dot-jar_FLINK-1496_0a4c7694 flink-runtime
flink bugs-dot-jar_FLINK-1531_21f47d9c flink-java
flink bugs-dot-jar_FLINK-1640_8f321c72 flink-core
flink bugs-dot-jar_FLINK-1686_1f726e48 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-1705_5308ac83 flink-runtime
flink bugs-dot-jar_FLINK-1761_380ef878 flink-runtime
flink bugs-dot-jar_FLINK-1820_39d526e6 flink-core
flink bugs-dot-jar_FLINK-1848_7164b2b6 flink-core
flink bugs-dot-jar_FLINK-1922_ccd574a4 flink-runtime
flink bugs-dot-jar_FLINK-1930_4dbf030a flink-runtime
flink bugs-dot-jar_FLINK-1951_adb321d6 flink-optimizer
flink bugs-dot-jar_FLINK-1978_0078c44e flink-java
flink bugs-dot-jar_FLINK-1985_495a5c3c flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2082_0cfa43d7 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2109_d594d024 flink-runtime
flink bugs-dot-jar_FLINK-2121_03340919 flink-core
flink bugs-dot-jar_FLINK-2294_fef9f115 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2412_a56aad74 flink-runtime
flink bugs-dot-jar_FLINK-2437_a41bc8cc flink-java
flink bugs-dot-jar_FLINK-2442_30761572 flink-java
flink bugs-dot-jar_FLINK-2447_5546a1ef flink-java
flink bugs-dot-jar_FLINK-2460_a17d4e82 flink-runtime
flink bugs-dot-jar_FLINK-2484_d738430c flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2515_06e2da35 flink-runtime
flink bugs-dot-jar_FLINK-2658_ce68cbd9 flink-contrib/flink-storm-compatibility/flink-storm-compatibility-core
flink bugs-dot-jar_FLINK-2707_3e233a38 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2713_63d9800e flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2734_8b40bb7a flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2754_68912126 flink-runtime
flink bugs-dot-jar_FLINK-2763_af477563 flink-runtime
flink bugs-dot-jar_FLINK-2800_b654e989 flink-java
flink bugs-dot-jar_FLINK-2802_88a97768 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2812_e494c279 flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2817_5dfc897b flink-staging/flink-streaming/flink-streaming-core
flink bugs-dot-jar_FLINK-2874_17e7b423 flink-java
flink bugs-dot-jar_FLINK-2964_76bebd42 flink-runtime
flink bugs-dot-jar_FLINK-2968_59685903 flink-streaming-java
flink bugs-dot-jar_FLINK-3011_5a86a0a1 flink-runtime
flink bugs-dot-jar_FLINK-3011_a402002d flink-runtime
flink bugs-dot-jar_FLINK-3052_8dc70f2e flink-optimizer
flink bugs-dot-jar_FLINK-3107_937963e3 flink-runtime
flink bugs-dot-jar_FLINK-3189_a5b05566 flink-clients
flink bugs-dot-jar_FLINK-3251_117ba95f flink-runtime
flink bugs-dot-jar_FLINK-3256_44061882 flink-runtime
flink bugs-dot-jar_FLINK-3260_6968a57a flink-runtime
flink bugs-dot-jar_FLINK-3267_ed3810b1 flink-java
flink bugs-dot-jar_FLINK-3314_8fc7e7af flink-streaming-java
flink bugs-dot-jar_FLINK-3342_8e3e2f8f flink-runtime
flink bugs-dot-jar_FLINK-3513_d90672fd flink-streaming-java
flink bugs-dot-jar_FLINK-3534_734ba01d flink-runtime
flink bugs-dot-jar_FLINK-3566_434e88fd flink-core
flink bugs-dot-jar_FLINK-3684_e3759a5e flink-libraries/flink-cep
flink bugs-dot-jar_FLINK-3740_f2f5bd5b flink-streaming-java
flink bugs-dot-jar_FLINK-3760_494212b3 flink-core
flink bugs-dot-jar_FLINK-3762_dc78a747 flink-core
flink bugs-dot-jar_FLINK-996_32a003d5 stratosphere-compiler
maven bugs-dot-jar_MNG-1856_faa5cf27 maven-project
maven bugs-dot-jar_MNG-1895_24db0eb9 maven-artifact
maven bugs-dot-jar_MNG-1895_806eaeb0 maven-artifact
maven bugs-dot-jar_MNG-1999_ad38e46b maven-project
maven bugs-dot-jar_MNG-2174_778f044e maven-project
maven bugs-dot-jar_MNG-2221_cc859f5c maven-project
maven bugs-dot-jar_MNG-2408_b92af0e4 maven-artifact-manager
maven bugs-dot-jar_MNG-2712_06090da4 maven-artifact-manager
maven bugs-dot-jar_MNG-2931_d7422212 maven-artifact
maven bugs-dot-jar_MNG-3092_5ffd8903 maven-artifact
maven bugs-dot-jar_MNG-3131_56cd921f maven-core
maven bugs-dot-jar_MNG-3131_f6f4ef5e maven-core
maven bugs-dot-jar_MNG-3991_2169c4a3 maven-model-builder
maven bugs-dot-jar_MNG-4383_0f3d4d24 maven-model-builder
maven bugs-dot-jar_MNG-4474_269c956e maven-compat
maven bugs-dot-jar_MNG-4512_8cb04253 maven-model-builder
maven bugs-dot-jar_MNG-4518_f5ebc72d maven-model-builder
maven bugs-dot-jar_MNG-4529_03a383e3 maven-model-builder
maven bugs-dot-jar_MNG-4565_c6529932 maven-model-builder
maven bugs-dot-jar_MNG-4648_83389c34 maven-model-builder
maven bugs-dot-jar_MNG-4915_1c3abfba maven-model-builder
maven bugs-dot-jar_MNG-4918_691a03a7 maven-core
maven bugs-dot-jar_MNG-4933_469d0096 maven-compat
maven bugs-dot-jar_MNG-4941_c4002945 maven-plugin-api
maven bugs-dot-jar_MNG-5003_a7d9b689 maven-core
maven bugs-dot-jar_MNG-5075_2eb419ed maven-core
maven bugs-dot-jar_MNG-5209_87884c7b maven-core
maven bugs-dot-jar_MNG-5209_ed651a4d maven-core
maven bugs-dot-jar_MNG-5212_712c4fff maven-core
maven bugs-dot-jar_MNG-5212_c53d95ce maven-core
maven bugs-dot-jar_MNG-5459_c225847e maven-aether-provider
maven bugs-dot-jar_MNG-5613_bef7fac6 maven-core
maven bugs-dot-jar_MNG-5645_af1ecd5f maven-artifact
maven bugs-dot-jar_MNG-5647_cdb8ad6d maven-model-builder
maven bugs-dot-jar_MNG-5655_96337372 maven-core
maven bugs-dot-jar_MNG-5687_3d2d8619 maven-core
maven bugs-dot-jar_MNG-5716_2d0ec942 maven-core
maven bugs-dot-jar_MNG-5727_ce6f0bfd maven-core
maven bugs-dot-jar_MNG-5742_6ab41ee8 maven-core

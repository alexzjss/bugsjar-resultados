# Piloto na nuvem (2026-11-15) - 6 bugs, só Maven

Relato da sessão de nuvem (os clones e logs ficaram em `/tmp/w` daquela sessão e não foram preservados;
este arquivo é tudo o que voltou). Prompt usado: [prompts/historico/piloto_6_bugs.md](../../../prompts/historico/piloto_6_bugs.md).

Ambiente: 4 vCPUs, 15 GB de RAM, OpenJDK 1.8 (apt), Maven 3.9.11, `.m2` limpo e compartilhado entre os bugs.
Cada bug rodou isolado (sem paralelismo), com `-Drat.skip=true -q`. Clone com `--depth 1` (1-2 s, fora da tabela).

| # | bug (módulo) | build | testes nuvem / local | falhas+erros nuvem / local | segundos nuvem / local |
|--:|---|---|---|---|---|
| 1 | OAK-888 (oak-commons) | ok | 7 / 7 | 1 / 1 | 12 / 8 |
| 2 | MNG-4695 (maven-model-builder) | ok | 83 / 83 | 2 / 2 | 12 / 25 |
| 3 | LOG4J2-127 (api) | ok | 47 / 47 | 2 / 2 | 6 / 29 |
| 4 | OAK-379 (oak-core) | ok | 266 / 266 | 1 falha + 16 erros / 1 | 29 / 43 |
| 5 | FLINK-2567 (flink-core) | ok | 956 / 956 | 6 / 6 | 25 / 55 |
| 6 | MATH-723 (raiz) | ok | 3197 / 3197 | 2 / 2 | 36 / 82 |

Comparação com `.bugs-dot-jar/test-results.txt` (linha final de "Tests run"):
- Bugs 1, 2, 3 e 5: bateram exatamente.
- Bug 4: referência 265 testes, 0 falhas, 16 erros; nuvem 266, 1 falha, os mesmos 16 erros
  ("No LoginModules configured for jackrabbit.oak", ex.: TraversingIndexQueryTest). A falha extra é
  `DefaultRevisionStoreTest.testRevisionHistory` (ordem de filhos num JSON; parece depender da JVM). O local também deu 1 falha.
- Bug 6: referência 1 falha, nuvem 2: `FastMathTest.checkMissingFastMathClasses` e `ISAACTest.testSeeding`.
  Provável efeito do OpenJDK 8 do apt, mais novo que o JDK da época.

Conclusão: a nuvem foi de 1,5 a 5 vezes mais rápida em 5 dos 6 bugs; o bug 1 foi mais lento por ter pago o
download inicial das dependências. A máquina é parecida com um PC comum; o ganho parece vir de disco e rede.
O local rodava 2 workers concorrentes no Windows, então a comparação favorece a nuvem.
O que atrapalhou: o apt só instalou o JDK 8 depois de `apt-get update`; o download do Adoptium foi bloqueado pelo proxy.

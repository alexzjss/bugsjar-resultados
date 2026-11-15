Rode a frente `lote1_fNN` deste repositório (Maven puro). Leia o `CLAUDE.md` e o `INSTRUCOES_CLAUDE.md` primeiro.

O `lote1` (888 bugs pendentes) foi dividido em 10 frentes independentes, `lotes/lote1_f01.txt` … `lotes/lote1_f10.txt`,
cada uma rodada por uma sessão de nuvem própria. Os bugs de cada frente são disjuntos: grave **só** em
`resultados/nuvem/lote1_fNN/`, nunca em outra pasta de `resultados/`.

1. Prepare: `apt-get update && apt-get install -y openjdk-8-jdk-headless` (o `rodar_bug.sh` passa a usar o JDK 8
   sozinho quando ele existe). Não troque o `JAVA_TOOL_OPTIONS` do ambiente: ele tem o proxy e o truststore.
2. Não precisa rodar o bug de teste: o script já foi validado nesta nuvem (MATH-723: 3197 testes, 2 falhas, 46 s).
3. Rode em segundo plano, com **4 workers** (mais que isso estoura os 16 GB de RAM nos testes de camel):
   `nohup bash ferramentas/nuvem/rodar_lote.sh lote1_fNN 4 > /tmp/lote1_fNN.out 2>&1 &`
   O script faz commit + push na branch atual a cada 10 min. Não rode duas instâncias ao mesmo tempo e não use
   `pkill` amplo (mata Maven de outros bugs e grava falhas falsas).
4. Acompanhe com Monitor (não com sleep). Se o lote terminar com bugs sem `result.json`, rode o mesmo comando de novo.
5. No fim: confira o `RESUMO.md`, faça commit e push final na sua branch. Não faça merge na `main` nem toque em outras
   branches. Responda com uma linha por status (ok / falha_build / timeout / ...), o tempo de relógio e as causas
   principais de falha.

Contexto já conhecido (não precisa investigar de novo):
- `camel-core` leva ~20 min por bug; flink `flink-runtime`/`flink-streaming-core` costuma estourar o timeout de 25 min.
- Falhas de ambiente esperadas: camel antigo não compila no JDK 8; alguns SNAPSHOTs não resolvem; log4j2 antigo
  pede `jconsole.jar`. Registre e siga.

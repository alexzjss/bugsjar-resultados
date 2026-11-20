Rode a frente `jaguar_jNN` deste repositório (Jaguar 2 + Jaguar 1). Tarefa mecânica: leia o `CLAUDE.md`, siga os
passos à risca, não investigue nem mude scripts.

Contexto: os 1071 bugs com Maven ok foram divididos em 20 frentes independentes e disjuntas,
`lotes/jaguar_j01.txt` … `lotes/jaguar_j20.txt` (~54 bugs cada, balanceadas pelo tempo do Maven puro). Cada bug:
um clone, um `mvn test` com o Jaguar 2 injetado no pom do módulo (agente JaCoCo 0.8.7 + listener do Surefire,
uma JVM, JDK 8) e depois o Jaguar 1 (`JaguarRunner` + `jacocoagent` em tcpserver) sobre as classes compiladas.
O pipeline já foi validado nesta nuvem (`resultados/nuvem/teste_jaguar/`). Grave **só** em
`resultados/nuvem/jaguar_jNN/`; não apague nada de outras pastas de `resultados/`.

1. Prepare (o usuário autorizou explicitamente criar o usuário comum `builder`, rodar Maven e Jaguar 1 com ele e
   instalar o JDK 7 oficial do Ubuntu e o Maven 3.8.8 como fallbacks):
   `bash ferramentas/nuvem/preparar_jaguar.sh`
   As últimas linhas têm que mostrar `jdk8`, `jconsole`, `javac7: ok` e `mvn3.8: ok`. Não troque o
   `JAVA_TOOL_OPTIONS` do ambiente (tem o proxy e o truststore).
2. Rode em segundo plano, com **3 workers** (o JaCoCo e o Jaguar guardam a cobertura de cada teste na memória):
   `nohup bash ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_jNN 3 > /tmp/jaguar_jNN.out 2>&1 &`
   O script faz commit + push na branch atual a cada 10 min. Não rode duas instâncias ao mesmo tempo e não use
   `pkill` amplo (mata Maven/Jaguar de outros bugs e grava falhas falsas).
3. Acompanhe com Monitor até o `rodar_lote.sh` sair (não use sleep). Mande uma linha de progresso a cada ~15 bugs
   (`wc -l resultados/nuvem/jaguar_jNN/resultados.csv`, quantos jaguar2/jaguar1 ok). Se terminar com bug sem
   `result.json`, rode o mesmo comando de novo (ele só faz os que faltam).
4. No fim: confira o `RESUMO.md`, faça commit e push final na sua branch. Se o push falhar, `git pull --rebase` na
   sua branch e push de novo. Não faça merge na `main` nem toque em outras branches.
5. Responda com: a tabela do `RESUMO.md`, o tempo de relógio, a contagem por status de cada ferramenta
   (`status`, `jaguar2`, `jaguar1`) e, para cada bug em que algum Jaguar não deu ok, uma linha
   `bug maven jaguar2 jaguar1 causa` (causa = primeira linha `[ERROR]` relevante do `maven.log.gz` ou a primeira
   exceção do `jaguar1/jaguar1_1.log.gz`). Diga o nome da branch.

Contexto já conhecido (não precisa investigar de novo):
- `camel-core` e flink `flink-runtime` são os bugs mais longos (dezenas de minutos cada, Jaguar 1 incluso).
- O Maven desta rodada roda com o agente do JaCoCo, uma JVM só e testes em sequência: o número de testes que
  falham pode diferir do Maven puro (ex.: testes que inspecionam campos por reflexão veem o `$jacocoData`). Isso é
  esperado e será comparado depois; não é erro.
- Status `jaguar2=sem_saida`: os testes rodaram e o listener não gravou nada mesmo com o Surefire 2.22.2.
  `jaguar1=sem_saida_rcN`: o `JaguarRunner` saiu sem gerar o XML. Registre e siga.

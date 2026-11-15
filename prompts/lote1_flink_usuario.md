Rode a frente `lote1_sNN` deste repositório (Maven puro, só flink). Tarefa mecânica: siga os passos à risca.

Contexto: são bugs de flink que deram timeout porque o container roda como root (testes que dependem de permissão de
arquivo, como `TaskManagerStartupTest.testIODirectoryNotWritable`, travam como root). O `rodar_bug.sh` já sabe rodar o
Maven como usuário comum quando `BUILD_USER` está definido. Grave **só** em `resultados/nuvem/lote1_sNN/`.

1. Prepare (o usuário autorizou explicitamente criar o usuário comum `builder` e rodar o Maven com ele):
   - `id builder || useradd -m -s /bin/bash builder`
   - JDK 8: `ls /usr/lib/jvm/java-8-openjdk-amd64` ou `apt-get update && apt-get install -y openjdk-8-jdk-headless`
   Não troque o `JAVA_TOOL_OPTIONS` do ambiente (tem o proxy).
2. Rode em segundo plano, 3 workers, timeout de 60 min por bug:
   `BUILD_USER=builder TIMEOUT_S=3600 nohup bash ferramentas/nuvem/rodar_lote.sh lote1_sNN 3 > /tmp/lote1_sNN.out 2>&1 &`
   Não rode duas instâncias e não use `pkill` amplo.
3. Acompanhe com Monitor até `rodar_lote.sh` sair (não use sleep). Bug sem `result.json` no fim: rode o mesmo comando de novo.
4. No fim: confira o `RESUMO.md`, commit e push final na sua branch. Não faça merge na `main`. Responda com uma linha
   por bug: `bug status testes falhas`.

Rode a repetição `lote1_rNN` deste repositório (Maven puro). Tarefa mecânica: siga os passos à risca, não investigue
nem mude scripts.

Contexto: são bugs que NÃO deram `ok` na rodada `lote1` (falha de build ou timeout). O `ferramentas/nuvem/rodar_bug.sh`
foi corrigido: compila com o javac do JDK 7 quando o javac 8 dá erro de compilação, desliga o bloqueio de http do
Maven 3.9 (`settings_nuvem.xml`), pula jacoco/clirr/yuicompressor e tenta o Maven 3.8.8 quando falta plexus-utils.
Grave **só** em `resultados/nuvem/lote1_rNN/`. Não apague nada de outras pastas de `resultados/`.

1. Confira o ambiente (o setup script deveria ter instalado tudo; se faltar algo, instale com estes comandos):
   - JDK 8: `ls /usr/lib/jvm/java-8-openjdk-amd64` ou `apt-get update && apt-get install -y openjdk-8-jdk-headless`
   - JDK 7 (só o javac é usado): `ls /opt/jdk7/usr/lib/jvm/java-7-openjdk-amd64/bin/javac`. Se faltar:
     `mkdir -p /opt/jdk7 && cd /tmp && for p in openjdk-7-jdk openjdk-7-jre-headless openjdk-7-jre; do curl -fsSO http://archive.ubuntu.com/ubuntu/pool/main/o/openjdk-7/${p}_7u211-2.6.17-0ubuntu0.1_amd64.deb && dpkg-deb -x ${p}_7u211-2.6.17-0ubuntu0.1_amd64.deb /opt/jdk7; done; cd -`
     (o usuário autorizou explicitamente instalar e usar esse JDK 7 oficial do Ubuntu).
   - Maven 3.8.8: `mkdir -p /opt/mvn38 && curl -fsSL https://archive.apache.org/dist/maven/maven-3/3.8.8/binaries/apache-maven-3.8.8-bin.tar.gz | tar -xz -C /opt/mvn38`
   - JDK 8 completo (um bug de log4j2 precisa do `jconsole.jar`): `apt-get install -y openjdk-8-jdk`; depois
     `update-alternatives --set java /usr/lib/jvm/java-8-openjdk-amd64/jre/bin/java`.
   Não troque o `JAVA_TOOL_OPTIONS` do ambiente (tem o proxy).
2. Rode em segundo plano, com 3 workers e timeout de 60 min por bug:
   `TIMEOUT_S=3600 nohup bash ferramentas/nuvem/rodar_lote.sh lote1_rNN 3 > /tmp/lote1_rNN.out 2>&1 &`
   O script faz commit + push na sua branch a cada 10 min. Não rode duas instâncias e não use `pkill` amplo.
3. Acompanhe com Monitor (até `rodar_lote.sh` sair), não com sleep. Se terminar com bug sem `result.json`, rode o
   mesmo comando de novo.
4. No fim: confira o `RESUMO.md`, faça commit e push final na sua branch. Não faça merge na `main` nem toque em outras
   branches. Responda com uma linha por bug: `bug status testes falhas` e, para os que não deram ok, a primeira linha
   `[ERROR]` relevante do `maven.log.gz`.

# Rodada Jaguar (Jaguar 2 + Jaguar 1): prompt de UMA frente

Cole o bloco abaixo numa sessão de agente (Claude, Codex, etc.) que tenha um terminal Linux como root, acesso à
internet e permissão de push neste repositório. Troque `NN` pelo número da frente (`01` … `20`), nas 6 ocorrências.
São 20 frentes independentes: dispare uma sessão para cada uma; podem rodar ao mesmo tempo.

Requisitos da máquina: Linux (Debian/Ubuntu, com `apt`), 4 CPUs e 16 GB de RAM (foi o que a validação usou),
~10 GB livres em disco, acesso a github.com, repo1.maven.org, repository.apache.org, archive.ubuntu.com e
archive.apache.org.

---

Rode a frente `jaguar_jNN` do repositório `alexzjss/bugsjar-resultados` (Jaguar 2 + Jaguar 1 sobre o benchmark
Bugs.jar). Tarefa mecânica: siga os passos à risca; não investigue causas, não altere scripts e não rode outra
frente.

Contexto: os 1071 bugs com Maven ok foram divididos em 20 frentes disjuntas, `lotes/jaguar_j01.txt` …
`lotes/jaguar_j20.txt` (~54 bugs cada). Para cada bug o script clona a branch do bug em
`github.com/bugs-dot-jar/<projeto>`, roda um `mvn test` com o Jaguar 2 injetado no pom do módulo e depois o Jaguar 1
sobre as classes compiladas. Tudo já foi validado (`resultados/nuvem/teste_jaguar/`). Detalhes técnicos, se
precisar: seção "Rodada Jaguar" do `INSTRUCOES_CLAUDE.md`.

Regras:
- Grave **só** em `resultados/nuvem/jaguar_jNN/`. Não apague nem edite nada fora dessa pasta (em especial
  `dados/estado_bugs.csv`, que é atualizado depois, na consolidação).
- Trabalhe **só** na branch `jaguar-jNN`. Não faça merge na `main` e não dê push em outra branch.
- **Nunca** dê push nos repositórios `bugs-dot-jar/*` (eles só são clonados para leitura).
- Não substitua dados por resumos: logs, relatórios e matrizes ficam completos (o script já comprime o que é grande).

Passos:

1. Clone e crie a branch (se já estiver dentro do repositório, só a parte do `git checkout`):
   ```bash
   git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados
   git checkout -b jaguar-jNN origin/main   # se a branch já existir no remoto: git checkout jaguar-jNN
   ```
   Confirme que `git push -u origin jaguar-jNN` funciona antes de seguir.

2. Prepare a máquina (o dono do repositório autorizou criar o usuário comum `builder`, rodar Maven e Jaguar 1 com ele,
   e instalar o JDK 8, o JDK 7 oficial do Ubuntu e o Maven 3.8.8):
   ```bash
   bash ferramentas/nuvem/preparar_jaguar.sh
   ```
   As últimas linhas têm que mostrar `jdk8: javac 1.8...`, `jconsole: ...jconsole.jar`, `javac7: ok`, `mvn3.8: ok` e um
   `mvn: Apache Maven 3.x` (se o `mvn` faltar, instale o Maven 3.9 do apt ou de archive.apache.org). Se a máquina usa
   um proxy configurado em `JAVA_TOOL_OPTIONS`, não mexa nessa variável.

3. Rode a frente em segundo plano, com **3 workers** (mais que isso estoura 16 GB de RAM):
   ```bash
   nohup bash ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_jNN 3 > /tmp/jaguar_jNN.out 2>&1 &
   ```
   O script faz commit + push na branch atual a cada 10 min sozinho. Não rode duas instâncias ao mesmo tempo e não
   use `pkill`/`killall` amplos (matam Maven e Jaguar de outros bugs e gravam falhas falsas).
   Leva várias horas (estimativa: 6 a 10 h de relógio).

4. Acompanhe até o processo `rodar_lote.sh` sair. Verifique a cada 5 a 10 min (sem ficar em loop apertado):
   ```bash
   pgrep -f 'rodar_lote.sh jaguar_jNN' >/dev/null && echo rodando || echo terminou
   tail -n +2 resultados/nuvem/jaguar_jNN/resultados.csv | wc -l     # bugs concluídos (de ~54)
   tail -n +2 resultados/nuvem/jaguar_jNN/resultados.csv | cut -d';' -f5,6 | sort | uniq -c   # jaguar2;jaguar1
   ```
   Mande uma linha de progresso a cada ~15 bugs. Se a sessão cair ou a máquina reiniciar, repita os passos 2 e 3:
   o script é retomável (bugs com `result.json` são pulados).

5. Quando terminar: confira se todos os bugs da lista têm resultado
   ```bash
   grep -vcE '^\s*(#|$)' lotes/jaguar_jNN.txt; ls resultados/nuvem/jaguar_jNN/*/*/result.json | wc -l
   ```
   Se faltar algum, rode o passo 3 de novo (ele só faz os que faltam). Depois confira que
   `resultados/nuvem/jaguar_jNN/RESUMO.md` existe e faça o commit e push final:
   ```bash
   git add resultados/nuvem/jaguar_jNN && git commit -m "jaguar_jNN: frente concluída" ; git push origin jaguar-jNN
   ```
   Se o push for recusado: `git pull --rebase origin jaguar-jNN` e push de novo.

6. Responda com: a tabela do `RESUMO.md`, o tempo de relógio, a contagem por status de cada ferramenta (colunas
   `status_maven`, `jaguar2`, `jaguar1` do `resultados.csv`) e, para cada bug em que algum Jaguar não deu ok, uma linha
   `bug maven jaguar2 jaguar1 causa` (causa = primeira linha `[ERROR]` relevante de `zcat .../maven.log.gz`, ou a
   primeira exceção de `zcat .../jaguar1/jaguar1_1.log.gz`). Termine com o nome da branch (`jaguar-jNN`).

Já se sabe (não precisa investigar):
- `camel-core` e flink `flink-runtime` são os bugs mais longos (dezenas de minutos cada).
- O Maven desta rodada roda com o agente do JaCoCo, numa JVM só e com testes em sequência: o número de testes
  falhando pode diferir do Maven puro (ex.: testes que inspecionam campos por reflexão veem o `$jacocoData`). É
  esperado; a comparação com o Maven puro é feita depois.
- `jaguar2=sem_saida`: os testes rodaram e o listener não gravou nada mesmo com o Surefire 2.22.2.
  `jaguar1=sem_saida_rcN`: o `JaguarRunner` saiu com código N sem gerar o XML. `timeout`: passou de 60 min.
  Tudo isso é registrado no `result.json`; apenas siga.

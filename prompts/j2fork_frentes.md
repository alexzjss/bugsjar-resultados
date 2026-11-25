# Rodada j2fork (fork c3nt4ur1 do Jaguar 2, com matriz de cobertura): prompt de UMA frente

Cole o bloco abaixo numa sessão de agente (Claude, Codex, etc.) que tenha um terminal Linux como root, acesso à
internet e permissão de push neste repositório. Troque `NN` pelo número da frente (`01` … `20`), em todas as
ocorrências. São 20 frentes independentes (`lotes/j2fork_f01.txt` … `f20.txt`, 57 a 59 bugs cada, **todos os 1158 bugs**
do Bugs.jar): dispare uma sessão para cada uma; podem rodar ao mesmo tempo.

Requisitos da máquina: Linux (Debian/Ubuntu, com `apt`), 4 CPUs e 16 GB de RAM, ~10 GB livres em disco, acesso a
github.com, repo1.maven.org, repository.apache.org, archive.ubuntu.com e archive.apache.org.

`BASE`: enquanto as ferramentas desta rodada não estiverem na `main`, a base é a branch
`claude/ecstatic-cray-tuk0q4`. Depois do merge na `main`, troque `BASE` por `main`.

---

Rode a frente `j2fork_fNN` do repositório `alexzjss/bugsjar-resultados`: o fork do Jaguar 2
(`github.com/c3nt4ur1/jaguar2`, commit 6e1d2f7, que gera `target/coverageMatrix.txt`) sobre o benchmark Bugs.jar.
Tarefa mecânica: siga os passos à risca; não investigue causas, não altere scripts e não rode outra frente.

Contexto: para cada bug do `lotes/j2fork_fNN.txt` o script clona a branch do bug em
`github.com/bugs-dot-jar/<projeto>`, injeta o fork no pom do módulo e roda um `mvn test` (JDK 8, uma JVM, testes em
sequência). Não há Jaguar 1 nesta rodada. Detalhes técnicos: seção "Rodada j2fork" do `INSTRUCOES_CLAUDE.md`.

**Autorização do dono (25/11/2026, pelo usuário nesta conversa):** você pode atualizar
`ferramentas/nuvem/rodar_bug_j2fork.sh` para a versão do commit `48a70dce2` (trava flock e timeout de 2 h para
`logging-log4j2`). Use exatamente este comando, sem editar nada à mão:
`cd bugsjar-resultados && git fetch -q origin claude/ecstatic-cray-tuk0q4 && git show FETCH_HEAD:ferramentas/nuvem/rodar_bug_j2fork.sh > /tmp/rb.sh && mv /tmp/rb.sh ferramentas/nuvem/rodar_bug_j2fork.sh && bash -n ferramentas/nuvem/rodar_bug_j2fork.sh`.
Essa é a única alteração de script permitida. Não mexa no lote que está rodando. Se o arquivo já tiver essa versão, não faça nada.

Regras:
- Grave **só** em `resultados/nuvem/j2fork_fNN/`. Não apague nem edite nada fora dessa pasta (em especial
  `dados/estado_bugs.csv`, atualizado depois, na consolidação).
- Trabalhe **só** na branch `j2fork-fNN`. Não faça merge na `main` e não dê push em outra branch.
- **Nunca** dê push nos repositórios `bugs-dot-jar/*` (só são clonados para leitura).
- Não substitua dados por resumos: logs, relatórios e matrizes ficam completos (o script comprime o que é grande).

Passos:

1. Clone e crie a branch (se já estiver dentro do repositório, só a parte do `git checkout`):
   ```bash
   git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados
   git checkout -b j2fork-fNN origin/BASE   # se a branch já existir no remoto: git checkout j2fork-fNN
   ```
   Confira que `ls lotes/j2fork_fNN.txt ferramentas/jaguar2_fork/m2` existe e que `git push -u origin j2fork-fNN` funciona.

2. Prepare a máquina (autorizado pelo dono: criar o usuário `builder`, instalar JDK 8, JDK 7 oficial do Ubuntu e Maven 3.8.8):
   ```bash
   bash ferramentas/nuvem/preparar_jaguar.sh
   ```
   As últimas linhas têm que mostrar `jdk8: javac 1.8...`, `jconsole: ...`, `javac7: ok`, `mvn3.8: ok` e um `mvn: Apache Maven 3.x`.
   Não mexa em `JAVA_TOOL_OPTIONS` (tem o proxy).

3. Teste rápido de sanidade (1 bug, ~8 min). Tem que dar `status=ok`, `jaguar2=ok`, `matriz=ok` e `matriz_consistente...=true`:
   ```bash
   BUILD_USER=builder bash ferramentas/nuvem/rodar_bug_j2fork.sh teste_fNN commons-math bugs-dot-jar_MATH-723_1352a70f .
   grep -E '"(status|jaguar2|matriz|matriz_[a-z_]+)"' resultados/nuvem/teste_fNN/commons-math/*/result.json
   rm -rf resultados/nuvem/teste_fNN
   ```
   Se algo falhar aqui, pare e relate (não tente consertar scripts).

4. Rode a frente em segundo plano, com **3 workers** (mais que isso estoura 16 GB de RAM):
   ```bash
   nohup bash ferramentas/nuvem/rodar_lote_j2fork.sh j2fork_fNN 3 > /tmp/j2fork_fNN.out 2>&1 &
   ```
   O script faz commit + push na branch atual a cada 10 min sozinho. Não rode duas instâncias ao mesmo tempo e não use
   `pkill`/`killall` amplos. Estimativa: ~22 h de relógio por frente: o fork reanalisa todas as classes a cada teste e ficou ~9x mais lento que o Jaguar 2 anterior no piloto (412 s contra 48 s no MATH-723). Se a sessão cair, repita os passos 2 e 4.

5. Acompanhe até o processo `rodar_lote.sh` sair (a cada 5 a 10 min, sem loop apertado):
   ```bash
   pgrep -f 'rodar_lote.sh j2fork_fNN' >/dev/null && echo rodando || echo terminou
   tail -n +2 resultados/nuvem/j2fork_fNN/resultados.csv | wc -l                         # bugs concluídos (de ~58)
   tail -n +2 resultados/nuvem/j2fork_fNN/resultados.csv | cut -d';' -f5,6 | sort | uniq -c   # jaguar2;matriz
   ```
   Mande uma linha de progresso a cada ~15 bugs. Se a sessão cair ou a máquina reiniciar, repita os passos 2 e 4
   (retomável: bugs com `result.json` são pulados).

6. Quando terminar, confira se todos os bugs têm resultado e faça o commit/push final:
   ```bash
   grep -vcE '^\s*(#|$)' lotes/j2fork_fNN.txt; ls resultados/nuvem/j2fork_fNN/*/*/result.json | wc -l
   git add resultados/nuvem/j2fork_fNN && git commit -m "j2fork_fNN: frente concluída" ; git push origin j2fork-fNN
   ```
   Se faltar bug, rode o passo 4 de novo. Se o push for recusado: `git pull --rebase origin j2fork-fNN` e push de novo.

7. Responda com: a tabela do `RESUMO.md`, o tempo de relógio, a contagem por status (`status_maven`, `jaguar2`, `matriz`
   do `resultados.csv`) e, para cada bug em que `jaguar2` ou `matriz` não deu ok, uma linha
   `bug maven jaguar2 matriz causa` (causa = primeira linha `[ERROR]` relevante de `zcat .../maven.log.gz`).
   Termine com o nome da branch (`j2fork-fNN`).

Já se sabe (não precisa investigar):
- Os bugs com `maven_melhor=falha_build` (87, espalhados nas frentes) provavelmente falham de novo; é esperado.
- `camel-core` e `flink-runtime` são os mais longos. O timeout por tentativa é 5 h.
- O número de testes falhando pode diferir do Maven puro (agente JaCoCo, uma JVM): esperado.
- A matriz do fork (`coverageMatrix.txt`) tem uma linha por teste e `+`/`-` (passou/falhou) no fim; os nomes dos testes e as
  colunas (`classe:linha`) vêm de um listener auxiliar nos arquivos `coverageMatrix.testes.txt` e `coverageMatrix.colunas.txt`.

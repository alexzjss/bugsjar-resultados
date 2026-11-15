# maven_lotes — `mvn test` puro em lotes sobre o Bugs.jar

Um único script, `mvnlote.py` (só biblioteca padrão do Python), roda o Maven
sem Jaguar/JFLP em todos os bugs, em paralelo, de forma retomável.

## Uso

```
python mvnlote.py inventario     # lê os branches e grava out/_bugs.jsonl (refazer só se o dataset mudar)
python mvnlote.py rodar          # executa a fila; pode ser interrompido e retomado
python mvnlote.py status         # andamento, bugs em curso, ETA
python mvnlote.py relatorio      # RESUMO.md + resultados.csv + resultados.jsonl
python mvnlote.py parar          # termina os bugs em curso e sai (--agora mata tudo)
python mvnlote.py limpar         # apaga os worktrees de trabalho (mantém o repositório Maven local)
```

Opções do `rodar`: `--projetos camel wicket`, `--bugs REGEX`, `--limite N` (piloto), `--workers N` (fixo),
`--jdk 7|8|11`, `--refazer`, `--refazer-status timeout travado`, `--refazer-causa compilacao jdk_incompativel`,
`--incluir-anteriores`.

## Painel (TUI)

```
python painel.py             # painel no terminal: escolhe projetos/workers, vê estimativas, inicia e acompanha
python painel.py --instalar  # cria "Lote Bugs.jar" na Área de Trabalho e no Menu Iniciar (via Lote-BugsJar.cmd)
python painel.py --auto      # abre e já retoma o lote com as últimas escolhas (é o que o boot usa)
```

- Teclas: `enter` iniciar · `←→` workers (também com o lote rodando: vai para o `config.json`, aplicado em até 10 s)
  · `m` fixo/adaptativo · `1-8` projetos · `j` JDK · `b` liga/desliga início com o Windows (atalho na pasta Startup)
  · `p` parar após os atuais · `k k` parar agora · `q` fechar (o lote continua; reabrir reconecta).
- O lote é criado via WMI, fora da árvore de processos do terminal: fechar a janela não o derruba.
- RAM/CPU estimados: mediana por projeto de `ram_pico_mb` / `cpu_s` (medidos pelo Job Object em cada bug);
  antes de 3 medidas usa um palpite (marcado com `*`). A recomendação de workers usa a RAM livre *agora*.
- Escolhas do painel ficam em `painel.json`; saída do processo do lote em `out/_rodar.stdout.log`.

## O que é executado em cada bug

```
mvn -B -ntp -V -s settings.xml -Dmaven.repo.local=E:\bjm\repo
    -Dmaven.test.failure.ignore=true  <skips de RAT/checkstyle/enforcer/license/sniffer/findbugs/pmd/javadoc>
    -pl <módulo(s) do patch> -am  test
```

- **Escopo**: só o(s) módulo(s) tocados pelo `developer-patch.diff` (pom.xml mais próximo de cada arquivo),
  com `-am` para compilar o que eles precisam dentro do reator. É como o próprio dataset gerou o
  `.bugs-dot-jar/test-results.txt` (ex.: Camel = só `camel-core`). Rodar o reator inteiro era o que
  estourava o tempo. Em projeto de módulo único (commons-math) é o `mvn test` da raiz.
  Os testes dos módulos de que o alvo depende também rodam; ficam separados em `testes_dependencias`.
- **Sem instalar nada**: fase `test`, resolução pelo reator. Nenhum SNAPSHOT de um bug vaza para outro.
- **Ambiente igual para todos**: JDK 8 + Maven 3.9, `settings.xml` que espelha tudo no Maven Central,
  `JAVA_TOOL_OPTIONS=-Dfile.encoding=UTF-8 -Duser.language=en -Duser.country=US` (a referência foi gerada em
  Linux en_US), checkout com LF (`core.autocrlf=false`), `TEMP` próprio por worker em `E:\bjm\tmp`.
- Se o módulo não está no reator da raiz, roda só ele (`-f módulo/pom.xml`, `modo = modulo_isolado`).
  Falha transitória de rede/trava é repetida até 2 vezes.

## Por que é rápido

- **Worktree persistente por worker e projeto** (`E:\bjm\wt\<slot>\<projeto>`): trocar de bug é um
  `git checkout` incremental + `git clean`, não um checkout completo. Fila ordenada por número da issue.
- **Repositório Maven local único** em `E:\bjm\repo`, compartilhado entre os processos com travas por
  arquivo do Maven 3.9 (baixa cada artefato uma vez).
- **Concorrência adaptativa**: começa com `min_workers` e admite mais um bug a cada 20 s enquanto a CPU
  média estiver abaixo de `cpu_alvo` e houver `ram_livre_min_gb`, até `max_workers`. Os testes do Camel
  passam a maior parte do tempo dormindo, então cabem mais em paralelo do que os do Oak.
- **Fila proporcional**: cada vaga vai para o projeto com mais tempo de referência restante por worker ativo,
  misturando bugs leves e pesados em CPU.
- **Limite por bug** = 4 × tempo da referência + 10 min (entre 15 e 90 min) e corte por 15 min sem saída.
  O Maven roda dentro de um Job Object do Windows: matar o job mata a árvore inteira (sem JVM órfã).
- Mavens em prioridade abaixo do normal (a máquina continua usável) e o Windows não suspende durante o lote.

## Saídas

`out/<projeto>/<bug>/`
- `result.json`: status, causa, goal que falhou, comando, tempos, testes do módulo alvo, testes que falharam,
  comparação com a referência (`ref_reproduzida`, `ref_ausentes`, `falhas_extras`).
- `maven.log.gz`: log completo.
- `tests.tsv.gz`: um teste por linha (`módulo, classe, método, P/F/E/S, tempo`), lido dos XML do Surefire.
- `tentativas/`: resultados antigos quando o bug é refeito.

`status`: `ok` (build passou e o módulo alvo rodou testes), `sem_testes`, `falha_build` (+ `causa`), `timeout`,
`travado`, `checkout_falhou`, `erro_interno`. `testado_antes` = já testado em rodadas antigas
(JFLP/pipeline ou `E:\bugsjar-maven-puro` com BUILD SUCCESS); esses não são repetidos sem `--incluir-anteriores`.

## Ajustes

Crie `config.json` nesta pasta com as chaves que quiser sobrepor (veja `CFG_PADRAO` no script): caminhos de
JDK/Maven, `work`, `min_workers`, `max_workers`, `cpu_alvo`, limites de tempo, flags.

## Escada de JDK (8 → 7 → 6)

Se a compilação falha, o mesmo bug é refeito na hora com um javac mais antigo (o Maven continua no JDK 8):
8 → 7 (Zulu 7) → 6 (Zulu 6, `relatorios_cobertura\_tools\jdks\zulu6.22.0.3-jdk6.0.119-win_x64`).
O javac 6 aceita inferências de genéricos que o 7 e o 8 rejeitam (Wicket 1.4/1.5: `incompatible types` em
`ClassStreamHandler`/`ValueMap`), como no build original. Os logs dos degraus anteriores ficam em `maven.jdk8.log.gz`
e `maven.jdk7.log.gz`.

- O javac é forçado pela extensão (`-Dmvnlote.javac`, que injeta `fork`/`executable` em todo maven-compiler-plugin):
  versões antigas do plugin (2.0.2) ignoram `-Dmaven.compiler.fork` e compilavam com o javac 8 mesmo no degrau 7.
- Os testes rodam no JDK 7 (`-Djvm`). Se o Surefire antigo (2.4) falha com `Currency data format is incorrect`
  (ele copia o `java.home` do Maven para o fork), o bug é refeito com os testes na JVM do Maven (`testes_jvm` no result).

Segunda passada típica, só nas falhas de compilação (começando no 7 para pular o degrau 8 já tentado):

```
python mvnlote.py rodar --refazer-causa compilacao jdk_incompativel --jdk 7
```

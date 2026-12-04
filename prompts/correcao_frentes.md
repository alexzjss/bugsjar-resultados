# Rodada de correção (`corr`): prompt de UMA frente

Plano, números e justificativa: [prompts/correcao_plano.md](correcao_plano.md). Cada frente é uma sessão de agente independente
(terminal Linux como root, 4 CPUs, 16 GB, ~10 GB de disco, acesso a github.com, repo1.maven.org, repository.apache.org,
archive.ubuntu.com e archive.apache.org), podem rodar todas ao mesmo tempo. Escolha **um** bloco abaixo e troque os marcadores:

| marcador | valores |
|---|---|
| `LOTE` | nome do lote (`lote1_c01`, `lote1_c01..c02`, `jaguar_c01`…`jaguar_c11`, `jaguar_cm01..02`, `j2fork_c01`…`j2fork_c07`, `j2fork_cm01..02`) |
| `BASE` | `claude/funny-wright-dse601` enquanto não estiver na `main`; depois `main` |
| `WORKERS` | `3` (lotes `_cm01`, de memória: `1`) |

Todos os blocos: grave **só** em `resultados/nuvem/LOTE/`; trabalhe **só** na branch `corr-LOTE`; não dê push em nenhuma outra branch,
nunca nos repositórios `bugs-dot-jar/*`; não apague nem reescreva nada fora da sua pasta; não altere scripts (a correção já está neles);
dados completos (logs, relatórios, matrizes, nada de resumo no lugar do dado).

---

## Bloco A: Maven puro (`lote1_c01`)

Rode o lote `LOTE` (Maven puro) de `alexzjss/bugsjar-resultados`: 63 bugs que falharam no Maven. As causas já têm correção nos scripts:
48 do jackrabbit-oak (SNAPSHOT inexistente do Jackrabbit: `ferramentas/nuvem/ajustes_bug.sh` passa `-Djackrabbit.version=<release>`),
os demais refazem a tentativa com o `javac 7` corrigido (`preparar_jaguar.sh`).

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout -b corr-LOTE origin/BASE`
2. `bash ferramentas/nuvem/preparar_jaguar.sh` (as últimas linhas: `jdk8: javac 1.8`, `javac7: ok`, `mvn3.8: ok`).
3. Sanidade (1 bug): `bash ferramentas/nuvem/rodar_bug.sh teste_LOTE jackrabbit-oak bugs-dot-jar_OAK-135_438e31a7 oak-jcr` deve dar `status` `ok`
   em `resultados/nuvem/teste_LOTE/jackrabbit-oak/*/result.json`; depois `rm -rf resultados/nuvem/teste_LOTE`.
4. `BUILD_USER=builder nohup bash ferramentas/nuvem/rodar_lote.sh LOTE WORKERS > /tmp/LOTE.out 2>&1 &` (retomável; commit+push a cada 10 min).
5. A cada ~20 bugs mande uma linha de progresso (ok / falha / bugs por hora). No fim: confira `result.json` de todos os bugs do lote,
   rode de novo o mesmo comando para o que faltar, faça o push final e responda com a tabela do `RESUMO.md` e a lista dos que ainda falham, com a causa (`primeiro_erro`).

## Bloco B: Jaguar 2 + Jaguar 1 (`jaguar_c01`…`c11`, `jaguar_cm01..02`)

Rode o lote `LOTE` (Jaguar 2 original + Jaguar 1). Cada bug estava inválido em alguma das duas ferramentas; os scripts agora tratam: conflito de ASM
(passo 5: ASM 9.1 no `-Xbootclasspath/a` da JVM de teste), `SMTPAppenderTest` do log4j2 (porta 18199, um bug por vez), escopo do junit (wicket),
`-Xmx6g` em OutOfMemoryError (passo 6), Jaguar 1 com limite de 3 h, jackrabbit.version do oak.

1. Clone e branch como no bloco A (`corr-LOTE`) e `bash ferramentas/nuvem/preparar_jaguar.sh`.
2. Sanidade (1 bug, ~3 min): `BUILD_USER=builder bash ferramentas/nuvem/rodar_bug_jaguar.sh teste_LOTE accumulo bugs-dot-jar_ACCUMULO-1986_2d97b875 core`
   tem que dar `status=ok`, `jaguar2=ok`, `jaguar1=ok` (399 testes, ~630 linhas no CSV). Depois `rm -rf resultados/nuvem/teste_LOTE`.
3. `BUILD_USER=builder nohup bash ferramentas/nuvem/rodar_lote_jaguar.sh LOTE WORKERS > /tmp/LOTE.out 2>&1 &`
   (no `jaguar_cm01`: `OOM_XMX=6g` já é o padrão; use WORKERS=1).
4. Progresso e fim como no bloco A. Para cada bug que continuar inválido, diga em uma linha `jaguar2`/`jaguar1` e a causa (`tentativas.txt` e `primeiro_erro`).

## Bloco C: fork do Jaguar 2, matriz de cobertura (`j2fork_c01`…`c07`, `j2fork_cm01..02`)

Rode o lote `LOTE` (fork c3nt4ur1 do Jaguar 2). Os bugs tinham matriz ausente, sem colunas, inconsistente com os nomes ou parcial (timeout); os
scripts agora tratam ASM (passo 5), escopo do junit no wicket, SMTP do log4j2 (porta 18199; antes o `find` não achava o módulo `core`), heap do oak
(passo 6), jackrabbit.version.

1. Clone e branch como no bloco A e `bash ferramentas/nuvem/preparar_jaguar.sh`.
2. Sanidade (1 bug, ~3 min): `BUILD_USER=builder bash ferramentas/nuvem/rodar_bug_j2fork.sh teste_LOTE accumulo bugs-dot-jar_ACCUMULO-1986_2d97b875 core`
   tem que dar `jaguar2=ok`, `matriz=ok`, `matriz_linhas_testes=399`, `matriz_colunas=74640`, `matriz_consistente...=true`. Depois `rm -rf resultados/nuvem/teste_LOTE`.
3. `BUILD_USER=builder nohup bash ferramentas/nuvem/rodar_lote_j2fork.sh LOTE WORKERS > /tmp/LOTE.out 2>&1 &` (WORKERS=1 no `j2fork_cm01..02`).
4. Progresso e fim como no bloco A. Ao terminar, rode `python3 ferramentas/consolidacao/validar_formatos.py` e informe quantos bugs do lote ficaram
   com `fork_valido=sim` e quantos continuam inválidos (com `fork_problema`). Não commite o `dados/validacao_formatos.csv` (a consolidação faz isso).

## Bloco D: investigação do Camel no Maven (`lotes/investigar_camel_maven.txt`, 24 bugs)

Só diagnóstico e correção de script, num bug por vez, na branch `corr-investigar-camel`. 21 bugs falham com
`error: cannot access InitializingBean` em `DefaultManagementAgent.java` (camel-core) mesmo com javac 7, e 3 com POM pai `camel-parent:2.6-SNAPSHOT`
inexistente. Hipóteses a testar, nesta ordem: (1) `org.springframework:spring-beans` fora do classpath de compilação do `camel-core`
(escopo `optional/provided` no pom da época): ver `mvn dependency:tree -pl camel-core` e a árvore de dependências efetiva; (2) forçar uma versão
publicada do Spring por `-D` no `ajustes_bug.sh` (como o `jackrabbit.version`); (3) para o POM pai: `-Dcamel.version`/`-N` ou instalar o pai
local com `mvn -N install`. Documente cada tentativa em `resultados/nuvem/investigar_camel/NOTAS.md` e só altere `ferramentas/nuvem/ajustes_bug.sh`
(bloco novo, com comentário e bug piloto). Se um ajuste funcionar, rode os 24 com `rodar_bug.sh` e grave em `resultados/nuvem/lote1_c90/`.

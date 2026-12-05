# bugsjar-resultados

Resultados completos das execuções de **Maven**, **Jaguar 1** e **Jaguar 2** sobre o benchmark
[Bugs.jar](https://github.com/bugs-dot-jar/bugs-dot-jar) (1158 bugs de 8 projetos), as ferramentas usadas e os
lotes/prompts para continuar as execuções numa sessão de nuvem do Claude.

- Planilha geral das quatro ferramentas (Maven, Jaguar 1, Jaguar 2 e Jaguar 2 fork), com a causa de cada falha:
  [resultados/resultados_ferramentas.xlsx](resultados/resultados_ferramentas.xlsx), gerada por
  `python3 ferramentas/consolidacao/planilha_ferramentas.py` (rodar de dentro de `ferramentas/consolidacao`).
- Para o Claude: comece pelo [CLAUDE.md](CLAUDE.md) e pelo [INSTRUCOES_CLAUDE.md](INSTRUCOES_CLAUDE.md).
- Para disparar um lote pelo celular: crie uma sessão de nuvem neste repositório e cole um prompt de [prompts/](prompts/).
- Outros agentes (Codex etc.): [AGENTS.md](AGENTS.md).

## Rodada de correção (2026-12-04): leia primeiro

Os formatos foram conferidos arquivo a arquivo ([resultados/ANALISE_FORMATOS_E_FALHAS.md](resultados/ANALISE_FORMATOS_E_FALHAS.md),
[dados/validacao_formatos.csv](dados/validacao_formatos.csv)): o campo `status` superestima. Válidos de verdade, em 1158 bugs: Maven 1071,
Jaguar 1 1028, Jaguar 2 987, fork (matriz) 962 (+26 parciais por timeout); as quatro ferramentas juntas, 908. As causas das falhas foram
corrigidas nos scripts (ASM, SMTP do log4j2, escopo do junit no wicket, `jackrabbit.version` do oak, heap, `javac 7`) e provadas em pilotos
(`resultados/nuvem/teste_asm*`). O que falta rodar, em 14 frentes paralelas: [prompts/correcao_plano.md](prompts/correcao_plano.md).

## Estado (2026-12-05: rodada de correção consolidada; o resto é histórico)

Rodada de correção, consolidada na branch `corr-consolidado` (1158 bugs, bugs válidos antes → depois):
Maven 1071 → 1125; Jaguar 2 987 → 1105; Jaguar 1 1028 → 1116; fork (matriz) 962 → 1122.
Detalhe por ferramenta, causa de cada bug que segue inválido e lotes incompletos:
[resultados/nuvem/correcao_CONSOLIDADO.md](resultados/nuvem/correcao_CONSOLIDADO.md).
Lotes com resultado parcial ou faltando: `jaguar_c94` (3 de 6, PARCIAL), `jaguar_c07` (12 de 15), `j2fork_c02` (16 de 25).

Histórico (2026-11-15):

Estado por bug e por ferramenta: [dados/estado_bugs.csv](dados/estado_bugs.csv)
(gerado por `ferramentas/consolidacao/estado_bugs.py`).

Maven, rodada `maven_lotes` (a mais recente, ver [resultados/maven_lotes/RESUMO.md](resultados/maven_lotes/RESUMO.md)):

| projeto | bugs | testados antes | rodados | ok | falha_build | timeout | pendentes |
|---|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 98 | 36 | 1 | 1 | 0 | 0 | 61 |
| camel | 147 | 0 | 77 | 51 | 26 | 0 | 70 |
| commons-math | 147 | 58 | 1 | 1 | 0 | 0 | 88 |
| flink | 70 | 5 | 1 | 1 | 0 | 0 | 64 |
| jackrabbit-oak | 278 | 3 | 125 | 76 | 47 | 2 | 150 |
| logging-log4j2 | 81 | 5 | 16 | 14 | 0 | 2 | 60 |
| maven | 48 | 6 | 3 | 3 | 0 | 0 | 39 |
| wicket | 289 | 2 | 69 | 5 | 61 | 0 | 218 |
| **total** | **1158** | **115** | **293** | **152** | **134** | **4** | **750** |

Jaguar 1 e Jaguar 2 (catálogo de 2026-11-11, ver [resultados/matrizes_consolidadas/CATALOGO.md](resultados/matrizes_consolidadas/CATALOGO.md)):

| projeto | jaguar1 ok | jaguar2 ok |
|---|--:|--:|
| accumulo | 3 | 7 |
| camel | 1 | 3 |
| commons-math | 58 | 12 |
| flink | 4 | 6 |
| jackrabbit-oak | 2 | 9 |
| logging-log4j2 | 2 | 0 |
| maven | 4 | 12 |
| wicket | 3 | 4 |

Nuvem: [piloto de 6 bugs](resultados/nuvem/piloto/RESULTADO.md) (1,5 a 5 vezes mais rápido que o PC em 5 dos 6).
Maven puro na nuvem concluído (lote1 e repetições, ver [resultados/nuvem/lote1_CONSOLIDADO.md](resultados/nuvem/lote1_CONSOLIDADO.md)).
Próximo: rodada **Jaguar 2 + Jaguar 1** nos 1071 bugs com Maven ok, em 20 frentes `lotes/jaguar_j01.txt` … `j20.txt`,
prompt em [prompts/jaguar_frentes.md](prompts/jaguar_frentes.md) (uma sessão por frente, branch `jaguar-jNN`),
depois [prompts/jaguar_consolidar.md](prompts/jaguar_consolidar.md). Validação em `resultados/nuvem/teste_jaguar/`.
Outras IAs: [AGENTS.md](AGENTS.md).

## Organização

```
CLAUDE.md, INSTRUCOES_CLAUDE.md   guia para sessões do Claude
prompts/                          prompts prontos (lote1.md) e histórico (piloto, versões antigas)
lotes/                            listas de bugs para rodar (projeto bug modulos)
dados/                            índices: estado_bugs.csv, catalogo_bugs.jsonl, indice.csv
ferramentas/
  nuvem/                          scripts Linux: rodar_lote.sh, rodar_bug.sh, resumo_*.py, surefire_tsv.py,
                                  rodada Jaguar: preparar_jaguar.sh, rodar_lote_jaguar.sh, rodar_bug_jaguar.sh, injetar_jaguar2.py
  jaguar2/                        agente JaCoCo 0.8.7 (runtime) usado pelo Jaguar 2
  maven_lotes/                    mvnlote.py + painel.py (rodador em lotes do PC, Windows)
  pipeline_powershell/            run_bug*.ps1, run_batch.ps1 (Maven + Jaguar 1, primeira fase)
  consolidacao/                   consolidar*.py, catalogo.py, estado_bugs.py
  jaguar1/                        jars do Jaguar 1 e agente JaCoCo
  rascunhos/                      Run-JaguarBatch.ps1, run_all.ps1 (rascunhos antigos, não usar)
resultados/
  maven_lotes/                    rodada Maven em lotes (nov/2026): out/<projeto>/<bug>/{result.json,maven.log.gz,tests.tsv.gz}
  maven_puro/                     rodada Maven "puro" (11/11/2026): <projeto>/<bug>/{summary.txt,maven.log,checkout.log}
  pipeline_powershell/            pipeline PowerShell (out/2026): <projeto>/<bug>/{summary.json,maven.log,jaguar*.xml,control-flow.xml,...}
  jflp_studio/                    JFLP Studio: runs/<projeto>/<bug>/<data>-<ferramenta>/ e a base jflp.db
  matrizes_consolidadas/          consolidação das melhores saídas por bug e ferramenta (maven/jaguar1/jaguar2)
  nuvem/                          execuções nas sessões de nuvem: piloto/, lote1/, ...
```

## Convenções dos dados

- **Arquivos `.gz`**: todo arquivo de saída com 1 MB ou mais foi comprimido com gzip ao ser copiado
  (ex.: `control-flow.xml.gz`, `jacoco.exec.gz`). O conteúdo é o original, byte a byte: `gunzip -k arquivo.gz`.
  Nada foi resumido ou truncado. Total: 4,2 GB de saídas originais, 0,68 GB aqui (34 966 arquivos).
- **Fora do repositório** (de propósito): `checkout.zip` do JFLP (cópia do código-fonte do bug, reconstruível pela
  branch do Bugs.jar), JDKs, Mavens, venvs e caches, worktrees de trabalho e o `config.toml` do JFLP (tem um token).
- Caminhos `E:\...` e `C:\...` dentro dos logs e JSONs são do PC original.
- Separador dos CSVs: `;`, UTF-8.
- No Windows, clone com `git -c core.longpaths=true clone ...` (alguns caminhos do Camel passam de 260 caracteres).

## Fontes originais (PC)

| pasta aqui | origem no PC |
|---|---|
| `resultados/maven_lotes` | `E:\Documentos\GitHub\bugs-dot-jar\maven_lotes` |
| `resultados/maven_puro` | `E:\bugsjar-maven-puro` |
| `resultados/pipeline_powershell` | `E:\Documentos\GitHub\bugs-dot-jar\relatorios_cobertura` |
| `resultados/jflp_studio` | `E:\JFLP\home\runs\bugsjar` e `E:\JFLP\home\jflp.db` |
| `resultados/matrizes_consolidadas` | `E:\Documentos\GitHub\bugs-dot-jar\matrizes_consolidadas` |

Ferramenta JFLP Studio: repositório [alexzjss/jflp](https://github.com/alexzjss/jflp).

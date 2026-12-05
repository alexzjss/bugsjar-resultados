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

## Estado final (2026-12-05)

Os 1158 bugs têm saída **válida de verdade** (conferida pelo conteúdo, ver [dados/validacao_formatos.csv](dados/validacao_formatos.csv)) nas quatro ferramentas:

| Ferramenta | Antes da rodada de correção | Final |
|---|--:|--:|
| Maven | 1071 | 1158 |
| Jaguar 1 | 1028 | 1158 |
| Jaguar 2 | 987 | 1158 |
| Fork c3nt4ur1 (matriz) | 962 | 1158 |

Por projeto (todas as ferramentas válidas):

| projeto | bugs | Maven | Jaguar 1 | Jaguar 2 | fork | 4 ferramentas |
|---|--:|--:|--:|--:|--:|--:|
| accumulo | 98 | 98 | 98 | 98 | 98 | 98 |
| camel | 147 | 147 | 147 | 147 | 147 | 147 |
| commons-math | 147 | 147 | 147 | 147 | 147 | 147 |
| flink | 70 | 70 | 70 | 70 | 70 | 70 |
| jackrabbit-oak | 278 | 278 | 278 | 278 | 278 | 278 |
| logging-log4j2 | 81 | 81 | 81 | 81 | 81 | 81 |
| maven | 48 | 48 | 48 | 48 | 48 | 48 |
| wicket | 289 | 289 | 289 | 289 | 289 | 289 |
| **total** | **1158** | **1158** | **1158** | **1158** | **1158** | **1158** |

Estado por bug: [dados/estado_bugs.csv](dados/estado_bugs.csv). Planilha: [resultados/resultados_ferramentas.xlsx](resultados/resultados_ferramentas.xlsx).

**Ressalvas** (detalhes em [resultados/nuvem/correcao_CONSOLIDADO.md](resultados/nuvem/correcao_CONSOLIDADO.md), seção 6)
- Alguns bugs só ficaram válidos com alteração de código **na cópia de trabalho** da execução, registrada em `alteracoes.txt` de cada bug:
  OAK-1789 e OAK-2047 (x2) (fixture dos testes), LOG4J2-410 (código de teste) e LOG4J2-793 (código de produção). Outros usam só ajustes de build/ambiente.
- Quatro bugs do LOG4J2 (143, 310, 398, 492) têm matriz do fork parcial (timeout).
- "Válido" é de formato e conteúdo; não significa que todos os testes passam (há testes que falham de propósito, por ser o bug).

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

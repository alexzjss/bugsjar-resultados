# CATALOGO (guia para o Claude filtrar bugs e disparar execuções)

Dados: `catalogo_bugs.jsonl` (1 JSON por linha, 1158 bugs). Gerado por `_tools/catalogo.py`
(reexecutar atualiza: `E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe -I _tools\catalogo.py`).
Fontes somente leitura: branches git, `E:\JFLP\home\jflp.db` + `runs/*/run.json`, `relatorios_cobertura/*/summary.json`.
Outros arquivos da pasta: `LISTAGEM.md` (humano), `indice.csv`, `ANALISE.md` (diagnóstico de falhas), `<projeto>/<bug>/` (saídas copiadas).

## Campos de cada linha
- `projeto`, `bug` (nome do branch sem `origin/`), `issue`, `commit_fix`
- `patch_arquivos` (do developer-patch), `patch_so_main` (patch sem tocar em teste)
- `maven|jaguar1|jaguar2`: `{sucesso, status, tentativas, estado_fila (done/pending/running), run, quando, segundos, testes, falhas, testes_falhando[<=30]}`
  - `sucesso` = status ok/ok_testes_falhando (ou sucesso do pipeline PS). Sem `status` = nunca tentado.
  - status de falha: compilacao_falhou, plugin_incompativel, dependencia_nao_resolvida, timeout, jaguar_sem_saida, testes_nao_encontrados, checkout_falhou, interrompido, projeto_invalido, desconhecido
- `pipeline_ps`: resultado do pipeline PowerShell (maven, jaguar, `rank_patch` = posição da linha do patch no ranking Jaguar 1)
- `jaguar2_tem_matriz`: matriz de cobertura do Jaguar 2 disponível

## Estado em 2026-11-11
| projeto | bugs | maven ok | jaguar1 ok | jaguar2 ok |
|---|--:|--:|--:|--:|
| accumulo | 98 | 4 | 3 | 7 |
| camel | 147 | 0 | 1 | 3 |
| commons-math | 147 | 58 | 58 | 12 |
| flink | 70 | 5 | 4 | 6 |
| jackrabbit-oak | 278 | 3 | 2 | 9 |
| logging-log4j2 | 81 | 5 | 2 | 0 |
| maven | 48 | 6 | 4 | 12 |
| wicket | 289 | 2 | 3 | 4 |

(4 bugs do lote de 1162 não aparecem: o regex de branch não os achou; conferir com `git branch -a` se importar.)
A fila JFLP (lote 9) ainda tem ~3200 etapas pendentes, hoje só `jaguar2` está habilitado (`config.toml [cobertura] kinds`).

## Filtrar (exemplo)
```python
import json
R=[json.loads(l) for l in open(r'E:\Documentos\GitHub\bugs-dot-jar\matrizes_consolidadas\catalogo_bugs.jsonl',encoding='utf-8')]
# bugs de commons-math sem jaguar2:
[r['bug'] for r in R if r['projeto']=='commons-math' and not r['jaguar2']['sucesso']]
```
Rodar com `E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe -I`.

## Como executar mais (JFLP Studio, preferido)
Rodar de `E:\Documentos\GitHub\jflp` com `.\jflp.ps1 <cmd>` (ou `.venv\Scripts\python.exe -m sbfl ...`).
Chave de bug: `bugsjar/<projeto>/<bug>`.
- Um bug/uma ferramenta: `jflp run {maven|jaguar1|jaguar2} bugsjar/commons-math/bugs-dot-jar_MATH-1005_91d280b7`
- Lote específico: `jflp batch create <nome> maven,jaguar1,jaguar2 <chave>...` e depois `jflp batch run`
- Cobertura inteira: `jflp cobertura status | refazer [--todos] | sincronizar`, `jflp batch run --workers N`
- Opções úteis do run: `--all-tests`, `--jdk N`, `--maven V`, `--no-search`, `--refresh`
- Cuidado: só uma instância processa a fila (fechar `jflp ui`/`batch run` antes). A cobertura em lote está rodando em
  background no lote 9 (log `E:\JFLP\home\cobertura-j2-20261104.log`): conferir `jflp cobertura status` antes de disparar algo concorrente.
- Depois de rodar, reexecutar `_tools/catalogo.py` e `_tools/consolidar.py`.

## Pipeline PowerShell antigo (Maven + Jaguar 1)
`relatorios_cobertura/_tools/run_bug.ps1` / `run_batch.ps1` (JDKs/Mavens em `relatorios_cobertura/_tools/{jdks,mavens}`).
`Run-JaguarBatch.ps1` e `run_all.ps1` na raiz são rascunhos (o primeiro tem erros de sintaxe; `run_all.ps1` só roda `mvn test` em todo pom).

## Lacunas conhecidas
- Maven: camel 0/147, wicket 2/289, oak 3/278 (falhas de build; ver famílias em ANALISE.md §3).
- Jaguar 2: log4j2 0/81; JDK 17 não instalado; Wicket antigo (ex. WICKET-1677) precisa de JDK 6.
- `testes_falhando` vem do run.json e pode divergir entre Maven e Jaguar (conjunto de testes diferente).

## Maven puro (rodada 2026-11-11, sem JFLP)
- Rodador: `_tools/run_one_maven.sh <projeto> <bug>` (worktree isolado em `E:\bugsjar-maven-puro\_wt`, `mvn -B test -fae -Dmaven.test.failure.ignore=true`, timeout 25 min, reserva atomica por bug via `.claim`).
- Fila: `xargs -P 6 -L 1 bash run_one_maven.sh < _tools/lista_maven_puro.txt` (1052 bugs sem Maven). Para mais workers, iniciar outro `xargs` com a lista invertida (`tac`); a reserva evita duplicar.
- Resultado bruto: `E:\bugsjar-maven-puro\<projeto>\<bug>\{summary.txt,maven.log}`.
- Consolidar (reexecutavel): `jflp\.venv\Scripts\python.exe -I _tools\consolidar_maven_puro.py` -> `maven_consolidado.jsonl|csv` (todos os 1158 bugs, antigos + novos, com causa, goal que falhou, testes, modulos) e `maven_resumo.md`.
- Gargalo medido: CPU 100% e ~2 GB de RAM livres com 6 workers, entao mais workers nao aceleram.

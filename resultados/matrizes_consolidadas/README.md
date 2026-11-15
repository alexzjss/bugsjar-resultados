# matrizes_consolidadas

Consolidacao das execucoes de bugs (BugsJar) feitas no JFLP Studio e no pipeline PowerShell
(`relatorios_cobertura`). Gerado por `_tools/consolidar.py`; nao editar a mao, reexecute o script.

## Layout

- `<projeto>/<BUG_ID>/` - uma pasta por bug com pelo menos um sucesso.
  - `maven/`, `jaguar1/`, `jaguar2/` - so as ferramentas que tiveram sucesso. Cada uma tem `origem.txt`
    com o caminho da fonte escolhida.
  - `developer-patch.diff` - copiado do pipeline quando existe.
- `indice.csv` - uma linha por bug com pelo menos um sucesso (separador `;`, UTF-8 com BOM).
- `LISTAGEM.md` - todas as execucoes, sucessos e falhas, com resumos por projeto e ferramenta.
- `_tools/consolidar.py` - o script.

## Fontes (somente leitura)

1. JFLP Studio: `E:\JFLP\home\jflp.db` (tabela `runs`, benchmark `bugsjar`) e as pastas de
   execucao em `E:\JFLP\home\runs`.
2. Pipeline PowerShell: `E:\Documentos\GitHub\bugs-dot-jar\relatorios_cobertura\<projeto>\bugs-dot-jar_<BUG>\`.

## Criterio de sucesso

- JFLP: status comeca com `ok` e o arquivo de saida existe
  (maven: `outputs/maven-cauda.log`; jaguar1: `outputs/jaguar1.xml`; jaguar2: `outputs/jaguar2.csv` e `outputs/jaguar2.xml`).
- Pipeline maven: `summary.json` com `maven == "BUILD SUCCESS"`.
- Pipeline jaguar1: `summary.json` com `jaguar == "OK"` e `control-flow.xml` nao vazio.

## Regra de escolha (por bug e ferramenta)

1. Execucao JFLP bem-sucedida mais recente cujo `run.json` nao tem `origem: importado`.
2. Senao, a execucao JFLP importada bem-sucedida mais recente.
3. Senao, o resultado do pipeline PowerShell.

jaguar2 existe apenas no JFLP.

## Conteudo copiado

- maven: `run.json` + `maven-cauda.log` (JFLP) ou `summary.json` + `maven_failed_tests.txt` (pipeline).
- jaguar1: `jaguar1.xml` + `run.json` (JFLP) ou `control-flow.xml` renomeado para `jaguar1.xml` + `summary.json` (pipeline).
- jaguar2: `jaguar2.csv`, `jaguar2.xml`, `run.json` (JFLP).
- `jacoco.exec` e `surefire-reports/` nao sao copiados, para economizar espaco.

Os arquivos sao hard links (mesmo volume E:), sem custo extra de disco; se o link falhar, e feita copia.
As fontes sao somente leitura e o script nunca escreve nelas.

## Colunas de testes

`testes` = total de testes; `falhas` = falhas + erros.

## Como reexecutar

    E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe E:\Documentos\GitHub\bugs-dot-jar\matrizes_consolidadas\_tools\consolidar.py --dry-run
    E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe E:\Documentos\GitHub\bugs-dot-jar\matrizes_consolidadas\_tools\consolidar.py

A reexecucao substitui as pastas de bug, `indice.csv`, `LISTAGEM.md` e este `README.md`.
Pastas de bugs que deixaram de ter sucesso sao removidas.

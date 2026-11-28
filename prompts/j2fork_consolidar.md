# Rodada j2fork: prompt de consolidação (depois que as 20 frentes terminarem)

Cole numa sessão de agente com terminal e permissão de push neste repositório.

---

Consolide a rodada j2fork do repositório `alexzjss/bugsjar-resultados`. As 20 frentes rodaram nas branches
`j2fork-f01` … `j2fork-f20`, cada uma gravando só em `resultados/nuvem/j2fork_fNN/` (pastas disjuntas).

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout main`
2. Para cada NN de 01 a 20: `git fetch origin j2fork-fNN && git merge --no-edit FETCH_HEAD`. Branch inexistente: anote e siga.
   Conflito fora da pasta da frente: fique com a `main`; dentro dela: fique com a versão da frente.
3. Confira cada frente: `grep -vcE '^\s*(#|$)' lotes/j2fork_fNN.txt` contra `ls resultados/nuvem/j2fork_fNN/*/*/result.json | wc -l`.
   Liste as incompletas (reexecutar `prompts/j2fork_frentes.md` na mesma branch termina o que falta).
4. Escreva `resultados/nuvem/j2fork_CONSOLIDADO.md` e `resultados/nuvem/j2fork_consolidado.csv` com: tabela por projeto
   (bugs, maven ok, jaguar2 ok, matriz ok, matriz consistente), contagem por status, causas agrupadas dos que não deram ok
   (`primeiro_erro` dos `result.json`) e, por bug, linhas/colunas da matriz e testes falhando contra o Maven puro
   (`dados/estado_bugs.csv`, coluna `nuvem_lote`). Use só os dados; não resuma no lugar deles.
5. Atualize `dados/estado_bugs.csv` (nova coluna `j2fork`, por exemplo via `ferramentas/consolidacao/estado_bugs.py`), a seção
   "Estado" do `README.md`, faça commit e push na `main`.

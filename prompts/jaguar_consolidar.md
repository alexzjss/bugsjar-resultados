# Rodada Jaguar: prompt de consolidação (depois que as 20 frentes terminarem)

Cole numa sessão de agente com terminal e permissão de push neste repositório.

---

Consolide a rodada Jaguar do repositório `alexzjss/bugsjar-resultados`. As 20 frentes rodaram nas branches
`jaguar-j01` … `jaguar-j20`, cada uma gravando só em `resultados/nuvem/jaguar_jNN/` (pastas disjuntas, então os
merges não devem conflitar).

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout main`
2. Para cada NN de 01 a 20: `git fetch origin jaguar-jNN && git merge --no-edit FETCH_HEAD`. Se uma branch não
   existir, anote e siga. Se houver conflito fora de `resultados/nuvem/jaguar_jNN/`, fique com a versão da `main`
   (a frente não deveria ter mexido ali) e anote; dentro da pasta da frente, fique com a versão da frente.
3. Confira cada frente: `grep -vcE '^\s*(#|$)' lotes/jaguar_jNN.txt` contra
   `ls resultados/nuvem/jaguar_jNN/*/*/result.json | wc -l`. Liste as frentes incompletas (dá para terminá-las
   depois rodando de novo o `prompts/jaguar_frentes.md` na mesma branch: o script é retomável).
4. `python3 ferramentas/consolidacao/estado_bugs.py` (atualiza as colunas `jaguar2_nuvem`, `jaguar1_nuvem`,
   `jaguar_lote` de `dados/estado_bugs.csv`).
5. Escreva `resultados/nuvem/jaguar_CONSOLIDADO.md` com: tabela por projeto (bugs, maven ok, jaguar2 ok, jaguar1 ok,
   os dois ok), contagem por status de cada ferramenta, causas agrupadas dos que não deram ok (a partir de
   `primeiro_erro` e `jaguar1_primeiro_erro` dos `result.json`) e uma tabela por bug comparando o número de testes
   falhando nesta rodada com o do Maven puro (`dados/estado_bugs.csv` aponta o lote do Maven puro de cada bug em
   `nuvem_lote`; o `result.json` de lá tem `testes_falhando`). Use só os dados; não resuma no lugar deles.
6. Atualize a seção "Estado" do `README.md` com a tabela do Jaguar, faça commit e push na `main`.

# Rodada de correção: prompt de consolidação (depois que as frentes `corr-*` terminarem)

Cole numa sessão de agente com terminal e permissão de push neste repositório.

---

Consolide a rodada de correção de `alexzjss/bugsjar-resultados`. As frentes (`prompts/correcao_frentes.md`) rodaram nas branches `corr-<lote>`,
cada uma gravando só em `resultados/nuvem/<lote>/` (pastas disjuntas).

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout main` (ou a branch base do plano).
2. Para cada lote em `lotes/lote1_c*.txt lotes/jaguar_c*.txt lotes/j2fork_c*.txt`: `git fetch origin corr-<lote> && git merge --no-edit FETCH_HEAD`.
   Branch inexistente: anote e siga. Conflito fora da pasta do lote: fique com a base; dentro: com a versão da frente.
3. Confira cada lote: `grep -vcE '^\s*(#|$)' lotes/<lote>.txt` contra `ls resultados/nuvem/<lote>/*/*/result.json | wc -l`. Liste as incompletas.
4. Regenere, nesta ordem: `python3 ferramentas/consolidacao/validar_formatos.py`, `python3 ferramentas/consolidacao/reparar_saidas.py`,
   `python3 ferramentas/consolidacao/estado_bugs.py`, e (de dentro de `ferramentas/consolidacao`) `python3 planilha_ferramentas.py`.
5. Atualize a seção "Estado" do `README.md` e escreva `resultados/nuvem/correcao_CONSOLIDADO.md`: por ferramenta, bugs válidos antes e depois
   (`dados/validacao_formatos.csv`), o que continua falhando e a causa. Commit e push.

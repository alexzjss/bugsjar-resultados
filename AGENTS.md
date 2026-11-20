# Para agentes de IA (qualquer ferramenta)

Leia o [CLAUDE.md](CLAUDE.md) e o [INSTRUCOES_CLAUDE.md](INSTRUCOES_CLAUDE.md): apesar do nome, valem para qualquer
agente. Os prompts prontos estão em [prompts/](prompts/):

- rodada Jaguar 2 + Jaguar 1, uma frente por sessão: [prompts/jaguar_frentes.md](prompts/jaguar_frentes.md);
- consolidação da rodada Jaguar depois das 20 frentes: [prompts/jaguar_consolidar.md](prompts/jaguar_consolidar.md).

Regras que valem sempre: nunca dê push nos repositórios `bugs-dot-jar/*`; nunca apague nem reescreva nada em
`resultados/` fora da pasta do lote que você está rodando; dados de saída completos (arquivos grandes em `.gz`);
commit e push durante a execução, na branch indicada no prompt (não na `main`).

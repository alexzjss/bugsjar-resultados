# Para o Claude: leia isto primeiro

Este repositório guarda **todos os resultados** das execuções de Maven, Jaguar 1 e Jaguar 2 sobre o benchmark
Bugs.jar feitas até agora, mais as ferramentas e os lotes para novas execuções na nuvem.

1. Leia [INSTRUCOES_CLAUDE.md](INSTRUCOES_CLAUDE.md): o passo a passo de uma execução de lote, onde gravar, como salvar.
2. Veja o estado de cada bug em [dados/estado_bugs.csv](dados/estado_bugs.csv) (o que já rodou e o que falta).
3. Os lotes prontos para rodar estão em [lotes/](lotes/). Os prompts que o usuário manda estão em [prompts/](prompts/).
   Rodada atual: fork c3nt4ur1 do Jaguar 2 (matriz de cobertura) em 20 frentes, [prompts/j2fork_frentes.md](prompts/j2fork_frentes.md)
   (anterior: [prompts/jaguar_frentes.md](prompts/jaguar_frentes.md)).

4. Rodada de correção (2026-12-04): [prompts/correcao_plano.md](prompts/correcao_plano.md) e [resultados/ANALISE_FORMATOS_E_FALHAS.md](resultados/ANALISE_FORMATOS_E_FALHAS.md).

Regras que valem sempre:
- **Nunca** dê push nos repositórios `bugs-dot-jar/*` do GitHub; eles só são clonados para leitura.
- **Nunca** apague nem reescreva nada em `resultados/` que não seja do lote que você está rodando.
- Os dados de saída têm que ficar **completos** no repositório: logs inteiros, relatórios do Surefire, matrizes.
  Nada de resumir no lugar dos dados. Arquivos grandes vão comprimidos (`.gz`), nunca descartados.
- Salve (commit + push) durante a execução, não só no final: o ambiente da nuvem é descartável.

# Rodada final 2 (`corr6`): prompt de UMA frente

Contexto: [README.md](../README.md), [resultados/nuvem/correcao_CONSOLIDADO.md](../resultados/nuvem/correcao_CONSOLIDADO.md) e os `RESUMO.md` de
`resultados/nuvem/corr5_*/` (causas e correções já feitas, já mescladas nos scripts de `ferramentas/nuvem/`). Depois da rodada `corr5` só faltam
25 bugs, em 15 lotes `lotes/corr6_a.txt` … `corr6_o.txt` (formato `projeto bug modulos`):

| lotes | o que falta | ferramenta a corrigir |
|---|---|---|
| corr6_a … corr6_f | Jaguar 2 inválido (1 bug por lote: ACCUMULO-1544, ACCUMULO-3077, LOG4J2-104, 410, 56, 793) | Jaguar 2 |
| corr6_g … corr6_o | fork (matriz de cobertura) ausente (FLINK-2658 e wicket 1.3 a 1.5, 2 a 3 bugs por lote) | fork |

Todos os bugs já passam no Maven e no Jaguar 1 (exceto onde dito); o objetivo é deixar **a ferramenta que falta válida** sem estragar as outras.

## Prompt (troque `LOTE` pelo nome do lote)

Você cuida do lote `LOTE` de `alexzjss/bugsjar-resultados` (terminal Linux como root, 4 CPUs, 16 GB, ~10 GB de disco). Leia `CLAUDE.md`,
`INSTRUCOES_CLAUDE.md`, `resultados/nuvem/correcao_CONSOLIDADO.md` e os `RESUMO.md` de `resultados/nuvem/corr5_*/`.

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout -b corr6-LOTE origin/claude/funny-wright-dse601`
   e `bash ferramentas/nuvem/preparar_jaguar.sh`.
2. Para cada bug de `lotes/LOTE.txt`, veja a linha dele em `dados/validacao_formatos.csv` (`;`), `*_problema` e `*_dir`, e os logs da última tentativa em
   `resultados/nuvem/`. Descubra a **causa** e corrija em `ferramentas/nuvem/`, de preferência em `ajustes_bug.sh` num bloco só para o bug.
   Teste a correção antes de rodar o lote.
3. Rode só o que falta, com os comandos abaixo (retomáveis; a saída vai para `resultados/nuvem/jaguar_LOTE/` ou `resultados/nuvem/j2fork_LOTE/`):
   - Jaguar 2 (lotes a a f): `BUILD_USER=builder bash ferramentas/nuvem/rodar_lote_jaguar.sh LOTE 1`
   - fork (lotes g a o): `BUILD_USER=builder bash ferramentas/nuvem/rodar_lote_j2fork.sh LOTE 1`
4. **Não encerre o turno com `nohup` rodando**: o contêiner é recolhido e o trabalho morre. Espere num laço em primeiro plano
   (`sleep 540` repetido, sem ScheduleWakeup), com commit + push a cada ~10 min para `corr6-LOTE` (inclua as pastas `jaguar_LOTE`/`j2fork_LOTE`, `.gz` para o que for grande).
5. Valide com `python3 ferramentas/consolidacao/validar_formatos.py` (não commite `dados/validacao_formatos.csv`). Para cada bug diga se a ferramenta alvo ficou
   válida e se as outras continuam válidas. Se não for possível, causa em uma linha, evidência e o que foi tentado.
6. Escreva `resultados/nuvem/LOTE/RESUMO.md` (tabela por bug e ferramenta, causas, correções, e se alguma alterou código de teste), push final e responda com a tabela.

Regras: nunca dê push em `bugs-dot-jar/*`; só na branch `corr6-LOTE`; não apague nem reescreva `resultados/` fora do seu lote; dados completos
(logs inteiros, `.gz` para arquivos grandes); nunca edite um script de shell enquanto ele roda (copie, edite e rode a cópia); argparse precisa de
`--opt=-Xmx..`. Outras frentes editam o mesmo `ajustes_bug.sh` em paralelo: mantenha seu bloco pequeno e isolado por `case`/`if` do seu bug.
Se uma correção alterar o código de teste do bug, registre isso explicitamente no `RESUMO.md`.

Dicas:
- Jaguar 2 só lista linhas cobertas por testes que falham; `csv_vazio` costuma ser teste que falha sem executar o código do patch, ou falha de ambiente (SMTP do log4j2, porta, ordem de módulos).
  ACCUMULO-1544: a falha é em `@BeforeClass`. ACCUMULO-3077: a dependência `accumulo-test:1.7.0-SNAPSHOT` não resolve no módulo de teste.
- fork wicket: o checkout não tem `pom.xml` na raiz (há solução em `ajustes_bug.sh` para Maven/Jaguar; confira se o `rodar_bug_j2fork.sh` a aplica), compiler-plugin 2.0.2 ignora o javac 7,
  nome de arquivo de teste com caracteres não ASCII (WICKET-16). A matriz precisa de `coverageMatrix.txt` com colunas e linhas consistentes com os testes.

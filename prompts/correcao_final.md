# Rodada final de correção (`corr5`): prompt de UMA frente

Contexto: [README.md](../README.md) e [resultados/nuvem/correcao_CONSOLIDADO.md](../resultados/nuvem/correcao_CONSOLIDADO.md).
Os 56 bugs que ainda estão inválidos ou sem rodar em alguma ferramenta foram divididos em 6 lotes `lotes/corr5_a.txt` … `corr5_f.txt`
(formato `projeto bug modulos`). O objetivo é deixar **cada bug do seu lote válido em Maven, Jaguar 1, Jaguar 2 e fork** (matriz de cobertura),
descobrindo e corrigindo a causa quando não for válido.

| lote | grupo | modelo |
|---|---|---|
| corr5_a | Maven com falha de build: accumulo e oak (8) | sonnet |
| corr5_b | Maven com falha de build: wicket (10) | sonnet |
| corr5_c | Jaguar 2 com `csv_vazio`: log4j2, flink, accumulo (11) | sonnet |
| corr5_d | Heap do Oak (8) | sonnet |
| corr5_e | Jaguar 1 sem XML, Jaguar 2 com `linha_com_8_campos`, fork sem matriz no wicket (17) | sonnet |
| corr5_f | Só rodar: CAMEL-9700 (fork) e FLINK-2412 (fork) (2) | haiku |

## Prompt (troque `LOTE` pelo nome do lote)

Você cuida do lote `LOTE` de `alexzjss/bugsjar-resultados` (terminal Linux como root, 4 CPUs, 16 GB, ~10 GB de disco). Leia `CLAUDE.md`,
`INSTRUCOES_CLAUDE.md` e `resultados/nuvem/correcao_CONSOLIDADO.md` antes de começar.

1. `git clone https://github.com/alexzjss/bugsjar-resultados.git && cd bugsjar-resultados && git checkout -b corr5-LOTE origin/claude/funny-wright-dse601`
   e `bash ferramentas/nuvem/preparar_jaguar.sh`.
2. Para cada bug de `lotes/LOTE.txt`, veja a linha dele em `dados/validacao_formatos.csv` (`;`) e os logs em `resultados/` (`*_dir`, `*_problema`),
   descubra a **causa** da falha e corrija em `ferramentas/nuvem/` (de preferência em `ajustes_bug.sh`, num bloco só para o projeto/bug;
   não quebre os outros bugs). Teste a correção em 1 bug antes do lote inteiro.
3. Rode o lote nas quatro ferramentas, retomável:
   - Maven: `BUILD_USER=builder bash ferramentas/nuvem/rodar_lote.sh LOTE 2`
   - Jaguar 1 + Jaguar 2: `BUILD_USER=builder bash ferramentas/nuvem/rodar_lote_jaguar.sh LOTE 2` (Oak pesado: WORKERS=1)
   - fork (matriz): `BUILD_USER=builder bash ferramentas/nuvem/rodar_lote_j2fork.sh LOTE 2`
   Saídas só em `resultados/nuvem/LOTE/` (e nas pastas de saída que os scripts já criam por ferramenta).
4. **Não encerre o turno com `nohup` rodando**: o contêiner é recolhido e o trabalho morre. Espere num laço em primeiro plano
   (`sleep 540` repetido, sem ScheduleWakeup), fazendo commit + push a cada ~10 min para `corr5-LOTE`.
5. Valide com `python3 ferramentas/consolidacao/validar_formatos.py` (não commite `dados/validacao_formatos.csv`). Para cada bug diga se ficou
   válido nas quatro ferramentas. Se não: causa em uma linha e o que foi tentado. Resolva o que der; o que for impossível, documente com evidência.
6. Escreva `resultados/nuvem/LOTE/RESUMO.md` (tabela por bug e ferramenta, causas, correções feitas e se alteraram código de teste),
   push final e responda com a tabela.

Regras: nunca dê push em `bugs-dot-jar/*`; só na branch `corr5-LOTE`; não apague nem reescreva `resultados/` fora do seu lote; dados completos
(logs inteiros, `.gz` para arquivos grandes); nunca edite um script de shell enquanto ele roda (copie, edite e rode a cópia);
argparse precisa de `--opt=-Xmx..`. Se uma correção alterar o código de teste do bug, registre isso explicitamente no `RESUMO.md`.

Dicas por lote:
- `corr5_a`, `corr5_b`: veja o `primeiro_erro` no `result.json` do Maven e o `maven.log.gz`; as causas conhecidas já tratadas estão em `ajustes_bug.sh`.
- `corr5_c`: Jaguar 2 gera CSV só com linhas cobertas por teste que falha; `csv_vazio` pode ser teste falho que não executa o código do patch, SMTP do log4j2 ou ordem de módulos.
- `corr5_d`: o container tem 16 GB; teste `-Xmx` maiores (8g, 10g, 12g) com 1 worker e reduza paralelismo de testes do Surefire; fork e Jaguar 2 estouravam `Java heap space`.
- `corr5_e`: no Jaguar 1 veja variáveis de ambiente do Surefire (`env_surefire.py`), `jackson` ausente no classpath e `xml_sem_requirements`; no wicket do fork veja `sem_matriz`.
- `corr5_f` (haiku): só rodar o que falta com os comandos do passo 3 e reportar.

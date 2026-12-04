# Plano de execução da rodada de correção (`corr`)

Relatório com os achados e as provas: [resultados/ANALISE_FORMATOS_E_FALHAS.md](../resultados/ANALISE_FORMATOS_E_FALHAS.md).
Prompt de cada agente: [prompts/correcao_frentes.md](correcao_frentes.md). Consolidação: [prompts/correcao_consolidar.md](correcao_consolidar.md).

## O que falta (formato validado, não só `status`)

| ferramenta | válidos hoje | o que falta rodar | por quê falhou | espera-se recuperar |
|---|--:|--:|---|---|
| Maven | 1071 / 1158 | 87 | oak 49 SNAPSHOT do Jackrabbit; camel 24; wicket 10; accumulo 3; flink 1 | oak 49 (testado) + parte do wicket; camel só após a investigação |
| Jaguar 2 | 987 | 139 bugs (inclui 49 do oak) | ASM, SMTP do log4j2, junit do wicket, heap do oak | ~+90 a +130 |
| Jaguar 1 | 1028 | (mesmos lotes) | log4j2 em cascata do timeout, accumulo > 1 h | ~+35 a +60 |
| fork (matriz) | 962 (+26 parciais) | 176 bugs (inclui 49 do oak, 26 parciais) | ASM, junit do wicket, SMTP, heap | ~+110 a +160 |

Os números "espera-se" são estimativas a partir dos pilotos (7 bugs testados: 6 recuperados, ACCUMULO-1986, FLINK-1496, FLINK-2968, WICKET-1619, OAK-135, LOG4J2-139; o 7º, OAK-1081 por heap, não); o resultado real vem do `validar_formatos.py` depois.
Já resolvido sem rerodar: 9 arquivos refeitos em `resultados/derivados/` (3 CSVs do wicket, 6 matrizes do oak).

## Frentes (27 sessões haiku em paralelo, lotes re-divididos com 1,5 h por frente; cada um é uma sessão de nuvem com 4 vCPU, 3 workers)

Gerado por `python3 ferramentas/consolidacao/gerar_lotes_correcao.py` (balanceado por custo medido por projeto; ~2,5 h de relógio por frente).

| # | agente | lote (arquivo em `lotes/`) | runner | bugs | workers | relógio estimado |
|--:|---|---|---|--:|--:|--:|
| 1 | Maven puro | `lote1_c01` | `rodar_lote.sh` | 63 (oak 49, wicket 10, accumulo 3, flink 1) | 3 | ~2 h |
| 3–13 | Jaguar 2 + 1 | `jaguar_c01` … `jaguar_c11` | `rodar_lote_jaguar.sh` | 14 a 25 cada (139 no total) | 3 | ~2,7 h |
| 14–15 | Jaguar, heap do oak | `jaguar_cm01`, `jaguar_cm02` | `rodar_lote_jaguar.sh` | 6 | **1** (`XMX_INICIAL=6g`) | ~2 h |
| 16–22 | fork (matriz) | `j2fork_c01` … `j2fork_c07` | `rodar_lote_j2fork.sh` | 44 cada | 3 | ~2,3 h |
| 23–24 | fork, heap do oak | `j2fork_cm01`, `j2fork_cm02` | `rodar_lote_j2fork.sh` | 8 | **1** (`XMX_INICIAL=6g`) | ~2 h |
| 14 | Investigação Camel (Maven) | `investigar_camel_maven` | à mão, bug a bug | 24 | — | aberto |
| 15 | Consolidação (só depois de 1–13) | — | `correcao_consolidar.md` | — | — | ~30 min |

Notas de execução:
- Os lotes `_cm01` rodam com `XMX_INICIAL=6g` (já na 1ª tentativa o `-Xmx6g` entra no `argLine`; sem isso a 1ª tentativa gasta o timeout inteiro em GC):
  `XMX_INICIAL=6g BUILD_USER=builder nohup bash ferramentas/nuvem/rodar_lote_j2fork.sh j2fork_cm01 1 > /tmp/j2fork_cm01.out 2>&1 &`.
- **Risco conhecido (oak, lotes `_cm01`)**: no piloto OAK-1081 o `-Xmx6g` não eliminou o `Java heap space` (testes isolados continuam estourando; a rodada leva >40 min por tentativa). Por isso `XMX_INICIAL` já pula o passo 6 redundante, use `TIMEOUT_S=3600` e aceite o resultado como está: matriz válida com alguns testes em erro, ou `sem_saida`. Não insista além de uma execução; registre em `tentativas.txt`.
- log4j2 roda um bug por vez por máquina (trava `flock`) e a porta do SMTP é trocada; por isso os bugs do log4j2 estão espalhados entre as frentes, no máximo ~8 por frente.
- Ordem sugerida: dispare 1, 2–7 e 9–12 juntos. O 14 (camel) é independente e pode demorar mais.
- Cada frente: branch `corr-<lote>`, grava só em `resultados/nuvem/<lote>/`, commit/push automático a cada 10 min pelo `rodar_lote.sh`. Sem conflitos entre frentes.
- Pontos de parada: cada agente faz o teste de sanidade (ACCUMULO-1986: `jaguar2=ok`, 399 testes; fork: matriz 399 × 74640) antes do lote. Falhou ali = parar e avisar.
- Nomes dos lotes seguem os padrões que os consolidadores já leem (`lote1_*`, `jaguar_*`, `j2fork_*`); `dados_ferramentas.py` e `estado_bugs.py` dão prioridade ao resultado válido/mais novo.

## Depois

1. Consolidação (agente 15): merge das branches `corr-*`, `validar_formatos.py`, `reparar_saidas.py`, `estado_bugs.py`, `planilha_ferramentas.py`, README.
2. O que restar inválido vira uma segunda onda curta: camel (se a investigação achar ajuste), `Sem saída` sem causa, timeouts do accumulo.
3. Itens que **não** têm correção e devem ser declarados limitação no texto do trabalho: camel `$jacocoData` (10 bugs, matriz válida e ranking vazio),
   artefatos inexistentes no accumulo/flink (4 bugs), matrizes parciais por timeout que persistirem.


Nota (2026-12-04): rodada dobrada. Os lotes `lote1_c01..c02`, `jaguar_c01..c11`, `jaguar_cm01..02`, `j2fork_c01..c07`, `j2fork_cm01..02` foram regerados por `gerar_lotes_correcao.py 1.5`; o Bloco D usa duas sessões (`investigar_camel_maven_a/b`, resultados `lote1_c90/c91`). Os números por frente da tabela acima são do plano original; veja `dados/plano_correcao.csv`.

# Lote jaguar_w13 (rodada 4) - resumo

Lista: `lotes/jaguar_w13.txt` (cópia de `lotes/rodada4/jaguar_w13.txt`), 8 bugs do logging-log4j2 e jackrabbit-oak.
Pipeline: `ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_w13 3` (Maven, Jaguar 2 e Jaguar 1 em cada bug).
Início: 2026-11-22 04:02 UTC. Fim da primeira passada: 05:11 UTC. Tentativa 2 dos bugs com timeout: encerrada às 07:12 UTC.

## Estado por bug

| bug | módulo | maven | jaguar2 | jaguar1 | testes (falhas/erros) | tempo total |
|---|---|---|---|---|---|---|
| LOG4J2-1046_11960820 | log4j-core | ok | ok | ok | 759 (37/23) | 5 min |
| LOG4J2-1069_e9b628ec | log4j-core | ok | ok | ok | 774 (37/23) | 6 min |
| OAK-3903_690fb9f4 | oak-core | ok | ok | ok | 2920 (0/1) | 68 min |
| LOG4J2-104_3b12e13d | api | ok (21 erros) | sem_saida | ok | 45 (0/21) | 36 s |
| LOG4J2-1058_c8fd3c53 | log4j-slf4j-impl | ok | sem_saida | ok | 19 (0/1) | 59 s |
| LOG4J2-1061_86d8944f | log4j-slf4j-impl | ok | sem_saida | ok | 20 (0/1) | 70 s |
| LOG4J2-139_50e19247 | core | timeout | timeout | sem_saida_rc1 | 142 (4/18) parcial | 2 h (tentativa 2) |
| LOG4J2-1402_7792679c | log4j-core | timeout | timeout | sem_saida_rc1 | 107 (8/5) parcial | 2 h (tentativa 2) |

Contagem: 3 bugs com as três ferramentas `ok`; 3 com Maven e Jaguar 1 `ok` e Jaguar 2 `sem_saida`; 2 com timeout.

## Tentativas e correções

- **Primeira passada (todos):** pipeline padrão, `TIMEOUT_S=3600`, injetor da main sem alteração.
- **Jaguar 2 `sem_saida` (LOG4J2-104, 1058, 1061):** o `jaguar2.xml` foi gerado (o listener rodou) e o `jaguar2.csv` saiu vazio.
  - Pipeline já tinha tentado Surefire 2.22.2 forçado no 1058 (tentativa 4 automática); não repetido manualmente.
  - LOG4J2-104: 21 erros `ClassCastException: SimpleLogger cannot be cast to TestLogger` nos testes do módulo `api`, ausentes no log de referência do dataset. Causa não confirmada (suspeita: provider de teste do logger com a injeção de forkMode/argLine).
  - LOG4J2-1058 / 1061: 1 teste apenas; hipótese de que o código do módulo não é exercitado pelo teste, por isso o CSV ficou vazio. Não confirmada.
  - Nenhuma correção segura foi aplicada; o injetor da main não foi alterado.
- **Timeout (LOG4J2-139 e LOG4J2-1402):**
  - Tentativa 1 (`TIMEOUT_S=3600`): Maven travado. LOG4J2-139 em `SMTPAppenderTest` (servidor SMTP de teste, `Address already in use`/bind). LOG4J2-1402 em `AsyncAppenderQueueFullPolicyTest`. Maven morto pelo timeout antes de gravar `target/jaguar-cp.txt`, então o Jaguar 1 subiu sem as dependências (`NoClassDefFoundError: jackson`). Saída preservada em `<bug>/tentativa1/`.
  - Tentativa 2 (`TIMEOUT_S=7200`, ajuste de limite): repetiu o travamento no mesmo teste e estourou 2 h de novo. Sem resultado útil.
  - Conclusão: são travamentos de teste (não lentidão). Com a execução em um único JVM sequencial (exigência do Jaguar 2), esses testes de socket/SMTP/async não terminam. Corrigir isso exige mudança no pipeline (ex.: pular esses testes ou forks) e não foi feito aqui.

## Dados gravados

Cada `resultados/nuvem/jaguar_w13/<projeto>/<bug>/` tem `result.json`, `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`, `tentativas.txt`, `jaguar2/` e `jaguar1/`. Os bugs LOG4J2-139 e LOG4J2-1402 têm a tentativa 1 em `tentativa1/` (mesmo formato) e a tentativa 2 na raiz. `resultados.csv` tem uma linha por tentativa; os dois bugs aparecem duas vezes (a primeira linha é a tentativa 1).

Ambiente: `ambiente.txt` (4 vCPUs, 15 GB, JDK 8 para build, Maven 3.9.11 com fallback 3.8.8, javac 7 como fallback, usuário `builder`).

# Lote jaguar_w09 (rodada 4, 8 bugs Flink): resumo

Branch `jaguar-w09`. Lista: `lotes/rodada4/jaguar_w09.txt` (ligada como `lotes/jaguar_w09.txt`).
Pipeline: `ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_w09 3` (3 workers, 4 vCPU, 15 GB, JDK 8, Maven 3.9.11).
Tempo de relógio: 04:02 a 04:22 UTC (20 min), 8 bugs, 24 bugs/hora.

## Estado por bug

| bug | módulo | maven | jaguar2 | jaguar1 | testes | falhas | erros | linhas jaguar2.csv | ref reproduzida |
|---|---|---|---|---|--:|--:|--:|--:|---|
| FLINK-2713 | flink-streaming-core | ok | sem_saida | ok | 242 | 0 | 1 | 0 | n/a (ref sem falhas) |
| FLINK-2734 | flink-streaming-core | ok | sem_saida | ok | 275 | 2 | 0 | 0 | sim |
| FLINK-2802 | flink-streaming-core | ok | sem_saida | ok | 299 | 1 | 0 | 0 | n/a (ref sem falhas) |
| FLINK-2874 | flink-java | ok | sem_saida | ok | 1065 | 2 | 0 | 0 | sim |
| FLINK-3107 | flink-runtime | ok | **ok** | ok | 964 | 5 | 0 | 250 | n/a (ref sem falhas) |
| FLINK-3251 | flink-runtime | ok | **ok** | ok | 940 | 3 | 12 | 128 | n/a (ref sem falhas) |
| FLINK-3314 | flink-streaming-java | ok | sem_saida | ok | 243 | 1 | 0 | 0 | n/a (ref sem falhas) |
| FLINK-3684 | flink-libraries/flink-cep | ok | sem_saida | ok | 15 | 2 | 0 | 0 | sim |

Totais: maven ok 8/8, jaguar1 ok 8/8, jaguar2 ok 2/8 (sem_saida 6/8, todos com testes rodados e
`jacoco.exec` gravado pelo agente, mas `jaguar2.csv` e `jaguar2.xml` vazios).

## Jaguar 2: sem_saida (6 bugs)

Em todos os seis, o Surefire 2.22.2 forçado rodou os testes e o agente JaCoCo gravou `jacoco.exec`, mas o
`JaguarJUnitRunListener` não escreveu `target/jaguar2.csv`. Nenhuma mensagem de erro do listener aparece no log do
Maven. O mesmo padrão já aparece em 241 bugs das rodadas anteriores (`jaguar_b*`, `jaguar_j*`, `jaguar_k*`).

Tentativa de correção feita (1 de 2 permitidas), em `resultados/nuvem/jaguar_w09_tentativas/README.md`:
- FLINK-2713 sem o Surefire forçado (Surefire 2.18.1 do projeto, listener injetado): Maven `falha_build` (rc=1).
  Ou seja, o Surefire 2.22.2 é necessário para o build passar. Jaguar 2 seguiu `sem_saida`, Jaguar 1 falhou
  (sem classpath de teste completo, `NoClassDefFoundError org/mockito/stubbing/Answer`).
- Não houve segunda tentativa: o padrão é sistêmico (241 casos), e não encontrei a causa nos logs.
- O injetor da main não foi alterado.

## Jaguar 2 ok (2 bugs): o que diferencia

FLINK-3107 e FLINK-3251 (flink-runtime) gravaram `jaguar2.csv` com 250 e 128 linhas. São os únicos dois com
`jaguar2` ok neste lote. Ambos ficaram com o **Surefire 2.18.1 do projeto** (sem forçar 2.22.2; `tentativas.txt`
só tem as tentativas 0 e 1). Os seis `sem_saida` tiveram o Surefire 2.22.2 forçado (tentativa 4).
Isso sugere que a troca forçada do Surefire é o que impede o listener de gravar, mas só tenho esse indício: a única
tentativa de refazer um `sem_saida` sem a troca (FLINK-2713) falhou no build, então não isolei a causa.

## Obs.

- FLINK-3107 e FLINK-3251 têm log de Maven com "Kill (akka.actor.ActorKilledException)" e "There are test failures"
  esperados (testes de runtime com Akka e ZooKeeper). Os 12 erros de FLINK-3251 são de ZooKeeper.
- Saídas grandes em `.gz` como de costume. `jaguar1` tem `control-flow-1.xml` por bug.
- Aviso `cp: cannot create regular file '/tmp/jaguar_tools/settings_nuvem.xml'`: a cópia das ferramentas já existia
  (o cache de `/tmp/jaguar_tools` do `preparar_jaguar.sh`). Não afetou os bugs.

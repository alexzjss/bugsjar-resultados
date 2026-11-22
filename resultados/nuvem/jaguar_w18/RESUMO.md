# Lote jaguar_w18 (rodada 4): wicket, 8 bugs

Branch `jaguar-w18`. Pipeline: `ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_w18 3` com `rodar_bug_jaguar.sh` ajustado (ver abaixo). Injetor `injetar_jaguar2.py` **não** foi alterado.

## Estado por bug

| bug | maven | jaguar2 | jaguar1 | testes | falhas | erros | tentativas |
|---|---|---|---|--:|--:|--:|---|
| WICKET-1677_01a3dd66 | ok | ok | ok | 763 | 6 | 0 | 3 (javac 8 -> javac 7) |
| WICKET-16_3431e60d | falha_build | falha_build | ok | 0 | 0 | 0 | ver abaixo |
| WICKET-1886_5226978a | ok | ok | ok | 726 | 2 | 1 | 3 (javac 8 -> javac 7) |
| WICKET-1897_8ee095bf | ok | ok | ok | 794 | 1 | 1 | 3 (javac 8 -> javac 7) |
| WICKET-1931_986848f7 | ok | ok | ok | 723 | 3 | 0 | 3 (javac 8 -> javac 7) |
| WICKET-2057_e2d88568 | ok | ok | ok | 757 | 4 | 0 | 3 (javac 8 -> javac 7) |
| WICKET-2060_0578d6ee | ok | ok | ok | 760 | 10 | 0 | 3 (javac 8 -> javac 7) |
| WICKET-2079_ceac38b1 | ok | ok | ok | 764 | 1 | 1 | 3 (javac 8 -> javac 7) |

## Totais

- Os três ok (Maven, Jaguar 2, Jaguar 1): **7 de 8**.
- Maven ok: 7 de 8. Jaguar 2 ok: 7 de 8. Jaguar 1 ok: 8 de 8, mas no WICKET-16 o `ok` não tem valor (ver abaixo).

## WICKET-16 (falha)

- Maven: `falha_build`; Jaguar 2: `falha_build`; Jaguar 1: `ok` **sem valor**: rodou sobre as classes de teste parciais, com 0 testes executados (`tests.tsv` vazio). Não usar esse `ok` como resultado.
- Causa: o projeto mistura codificações. `CookieValuePersisterTest.java` está em ISO-8859-1 e `AbstractWebRequestCodingStrategyTest.java` em UTF-8, e há um arquivo com nome não ASCII (`NønÅsciiPäge.java`). Com `-encoding UTF-8` falha com "unmappable character" e depois `cannot find symbol NønÅsciiPäge` (javac 7); com `ISO-8859-1` o arquivo UTF-8 vira `illegal character`.

## Tentativas e correções (2 por bug, como pedido)

Tentativa 1 (`tentativa1/`): **os 8 falharam**. Dois problemas, ambos no pipeline (o injetor não mudou):
1. WICKET-16 não tem pom na raiz (cada módulo é um projeto Maven isolado; o dataset roda `mvn` dentro de `wicket/`). O `-pl wicket` falhava: "Could not find the selected project in the reactor".
2. Nos outros 7, o injetor troca o `junit` herdado (`provided`, 3.8.1) por `junit 4.12` com escopo `test`. O `src/main` do Wicket usa `junit.framework`, então a compilação falhava (`package junit.framework does not exist`).

Correções aplicadas em `ferramentas/nuvem/` (commit `78d204e20`):
- `rodar_bug_jaguar.sh`: se não há pom na raiz e o alvo é um único módulo com pom próprio, o módulo vira a raiz do Maven, do Jaguar 2 e do Jaguar 1 (o nome do módulo continua no resultado).
- `ajuste_junit_provided.py` (novo), chamado depois da injeção: se o pom efetivo declara o junit como `provided`, o junit injetado também fica `provided`. O JUnit 4 continua no classpath de teste, então o listener do Jaguar 2 funciona.

Tentativa 2 (`tentativa2/` e `wicket/` das 7 bugs): **7 ok nas três ferramentas**. Nos 7 o javac 8 deu erro de inferência genérica (ValueMap, ClassStreamHandler) e o pipeline caiu para o javac 7, que compila. WICKET-16 falhou de novo, pela codificação (ver acima).

Tentativa 3 no WICKET-16 (com `MVN_EXTRA=-Dproject.build.sourceEncoding=ISO-8859-1`, nova variável opcional de `rodar_bug_jaguar.sh`): **falhou**, pelo motivo da codificação mista. Com isso, as 2 correções permitidas para esse bug acabaram; não tentei mais.

## Ressalvas

- Os 7 bugs ok rodaram com o junit do pai `provided` (ajuste acima), diferente do pipeline puro; as contagens de testes servem para conferir a rodada. A comparação com a referência (`ref_reproduzida`, testes ausentes/extras em `result.json`) não foi analisada nesta rodada.
- Compilação: os 7 ok compilaram no javac 7 (fallback do pipeline), não no javac 8.
- `dados/estado_bugs.csv` não foi alterado (atualizado na consolidação, como no prompt).

## Arquivos

- `resultados.csv`: uma linha por bug (o WICKET-16 é a linha da última rodada).
- `tentativa1/`: primeira passada completa (8 falhas, com logs e `result.json`). `tentativa2/`: WICKET-16 da segunda passada.
- `wicket/<bug>/`: resultado final de cada bug (`result.json`, `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`, `jaguar2/`, `jaguar1/`, `tentativas.txt`).

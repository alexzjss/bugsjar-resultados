# corr5_a: Maven com falha de build, accumulo e oak (8 bugs)

Resultado: **os 8 bugs ficaram válidos nas quatro ferramentas** (Maven `ok`; Jaguar 2, Jaguar 1 e fork passam em `validar_formatos.py`).
Saídas: Maven em `resultados/nuvem/corr5_a/`, Jaguar 1 + 2 em `resultados/nuvem/jaguar_corr5_a/`, fork em `resultados/nuvem/j2fork_corr5_a/`
(o validador só lê `jaguar_*` e `j2fork_*`, e o `result.json` de cada ferramenta precisa de pasta própria; os lotes `lotes/jaguar_corr5_a.txt` e `lotes/j2fork_corr5_a.txt` são cópias de `lotes/corr5_a.txt`).

| bug | Maven | Jaguar 2 | Jaguar 1 | fork |
|---|---|---|---|---|
| ACCUMULO-366_db4a291f | ok | válido | válido | válido |
| ACCUMULO-412_5594b2e0 | ok | válido | válido | válido |
| ACCUMULO-412_be2fdba7 | ok | válido | válido | válido |
| OAK-1186_52372042 | ok | válido | válido | válido |
| OAK-4036_f4324736 | ok | válido | válido | válido |
| OAK-4397_e33516d5 | ok | válido | válido | válido |
| OAK-4420_d645112f | ok | válido | válido | válido |
| OAK-4431_7441a3d5 | ok | válido | válido | válido |

## Causas e correções

1. **ACCUMULO-366, 412 (x2): `wikisearch-ingest` não compila nem na referência.** O lote incluía `src/examples/wikisearch/ingest`; esse módulo tem
   `WikipediaPartitionedIngester` chamando métodos que `WikipediaConfiguration` não tem. O próprio `ref_test-results.txt` da referência termina em
   `wikisearch-ingest FAILURE`, sem testes. Correção: módulos do lote passam a `src/core,src/server` (`lotes/corr5_a.txt` e cópias). Não toca código de teste nem de produção.
2. **ACCUMULO, Jaguar 2 travava para sempre** (Maven com o listener, 1 h até o timeout). O `injetar_jaguar2.py` copia a configuração do Surefire
   com `combine.self="override"`; as `<environmentVariables>` (`ACCUMULO_HOME=../..`) estão só em `<pluginManagement>` do pai e se perdiam. Sem elas o
   `AccumuloClassLoader` monitora `/lib/ext`, o monitor morre com NPE e o primeiro teste que carrega classe espera. Correção em `ferramentas/nuvem/injetar_jaguar2.py`:
   lê as variáveis do pom efetivo (independente de namespace, o efetivo multi-módulo tem raiz sem namespace) e as recoloca na configuração injetada.
   Vale para o fork também (mesmo injetor). Registrado em `jaguar2/injecao.jsonl` (`alterado_no_surefire`).
3. **OAK-1186: `ResetDiff.java` sobrando no checkout bugado.** O `developer-patch.diff` *cria* esse arquivo, mas ele já está na árvore e chama
   `NodeDocument.removeDeleted`, que só o patch adiciona: oak-core não compila do zero (a referência compilou "2 source files" de forma incremental sobre classes velhas).
   Correção em `ajustes_bug.sh`: remove o arquivo quando o patch o cria e `removeDeleted` não existe. Só código de produção que é do patch; testes intactos. Registrado em `alteracoes.txt`.
4. **OAK-4036: `org.restlet.jee:org.restlet:2.1.1` não resolvia** (repositório `http://maven.restlet.org` bloqueado pelo Maven 3.9 e redirecionado).
   Correção: mirror `https://maven.restlet.talend.com` em `ferramentas/nuvem/settings_nuvem.xml` (`mirrorOf maven-restlet`). Sem mudança em código.
5. **OAK-4397, 4420, 4431:** o erro antigo (`jackrabbit-jcr-tests:2.13.0-SNAPSHOT`) já estava resolvido pelo bloco de `jackrabbit versão fixa` do `ajustes_bug.sh`; só precisavam rodar de novo.

## Alterou código de teste?

Não. Nenhuma correção mexe em arquivos de teste. Mudanças em código de produção: apenas a remoção de `ResetDiff.java` no OAK-1186 (arquivo criado pelo patch) e a retirada
do módulo `wikisearch-ingest` do build (módulo não compilável na própria referência).

## Observações

- `dados/validacao_formatos.csv` não foi commitado (regenerado só para conferir). A coluna `maven_ok` dele ainda mostra `falha_build` porque vem de `estado_bugs.csv`; o `result.json` de `corr5_a` tem `status: ok` nos 8.
- Os `result.json` do Jaguar de ACCUMULO-366 e 412_5594b2e0 vêm da 2ª execução do lote (após o conserto do injetor).

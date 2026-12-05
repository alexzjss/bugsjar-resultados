# corr6_b: ACCUMULO-3077 (Jaguar 2)

Saída completa em [`../jaguar_corr6_b/accumulo/bugs-dot-jar_ACCUMULO-3077_17654199/`](../jaguar_corr6_b/accumulo/bugs-dot-jar_ACCUMULO-3077_17654199/) (logs, Surefire, `jaguar2/*.csv|xml`, Jaguar 1).

| bug | Maven | Jaguar 2 | Jaguar 1 | fork (matriz) |
|---|---|---|---|---|
| ACCUMULO-3077_17654199 | ok (297 testes, 1 falha + 1 erro, como a referência) | **válido** (`jaguar2_test.csv`, 27 linhas; antes `csv_vazio`) | válido (inalterado, `jaguar_r11`) | válido (inalterado, `j2fork_c05`) |

Validação (`validar_formatos.py`): `jaguar2_valido=sim`, `jaguar2_itens=28`, `jaguar2_dir=jaguar_corr6_b/...`; Jaguar 1 e fork continuam `sim`.

## Causas (duas, em cascata)
1. **Dependência fora do reactor**: o módulo `test` depende de `accumulo-native:tar.gz:1.7.0-SNAPSHOT`, que só existe no reactor depois da fase `package`
   (não há SNAPSHOT publicado). Com `mvn test` o build falhava em `accumulo-test` ("Could not resolve dependencies"), então o teste que falha
   (`StatusCombinerMacTest`) nem rodava e as 3 tentativas do Jaguar 2 saíam sem CSV.
2. **Patch em outro módulo**: com o build passando, o CSV continuou vazio, porque o agente do módulo `test` só analisava `test/target/classes`,
   e o patch está em `server/base` (`Initialize`, `ReplicationTableUtil`). O `-Djaguar2.classesDirs` aceita vários diretórios (separador `:`).

## Correções (`ferramentas/nuvem/`)
- `ajustes_bug.sh`, bloco `ACCUMULO-3077_*`: `MVN_FASE=package`; `J2_EXTRA_MOD=test`, `J2_CLASSES_EXTRA=server/base/target/classes:server/tserver/target/classes`.
- `rodar_bug_jaguar.sh` / `rodar_bug_j2fork.sh`: a fase do Maven vem de `${MVN_FASE:-test}` (padrão inalterado). `rodar_bug_jaguar.sh`: monta `classesDirs` com os diretórios extras só para o módulo `J2_EXTRA_MOD`.
  Sem as variáveis, nada muda para os demais bugs.

## Código de teste
Nenhuma correção alterou código de teste ou do bug (só fase do Maven e diretórios de classes analisados). Registrado em `alteracoes.txt` do bug.

## Observação
Uma primeira execução foi interrompida por mim (apaguei `/tmp/w` com o lote ainda rodando); os resultados acima são da execução limpa final.

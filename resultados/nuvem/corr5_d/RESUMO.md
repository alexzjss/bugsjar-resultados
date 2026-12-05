# corr5_d: heap do Oak (8 bugs): resumo

Todos os 8 bugs ficaram **válidos nas quatro ferramentas** (validação por `ferramentas/consolidacao/validar_formatos.py`).

## Causa e correção

Não faltava heap: o `-Xmx` extra que os scripts passam à JVM de teste (`--argline-extra=-Xmx6g`) **nunca valia**. O `injetar_jaguar2.py`
monta o `argLine` como `<agente> <extra> <argLine original do projeto>`, e o `oak-jcr` (e o `oak-core`) declaram `-Xmx512m` no `argLine` do
Surefire. Na JVM vale o **último** `-Xmx`, então o 512 MB do projeto anulava o `-Xmx6g`, e os testes davam `OutOfMemoryError: Java heap space`
(`initializationError` em dezenas de classes, CSV vazio/sem saída no Jaguar 2, matriz do fork com linhas irregulares).

Correção (`ferramentas/nuvem/injetar_jaguar2.py`, `limpa_argline`): quando `--argline-extra` traz `-Xmx`, remove o `-Xmx` do `argLine` original do
projeto. Uso: `XMX_INICIAL=10g OOM_XMX=10g` com 1 worker. Testada primeiro no OAK-1081 (Jaguar 2: de `sem_csv` para 668 linhas, 0 `OutOfMemoryError`),
depois no lote inteiro. **Nenhum código de teste foi alterado** (nenhum `alteracoes.txt` com conteúdo foi gerado).

## Onde estão os dados

Os scripts do fork e do Maven reaproveitam a pasta do lote e pulam bugs com `result.json`, e o validador só reconhece `jaguar_*`/`j2fork_*`/`lote1_*`.
Por isso (mesma convenção das rodadas anteriores), uma pasta por ferramenta:
`resultados/nuvem/jaguar_corr5_d/` (Jaguar 2 + Jaguar 1), `resultados/nuvem/j2fork_corr5_d/` (fork), `resultados/nuvem/lote1_corr5_d/` (Maven);
listas: `lotes/corr5_d.txt`, `lotes/j2fork_corr5_d.txt`, `lotes/lote1_corr5_d.txt`.

## Tabela

| bug | Maven (testes/F/E) | Jaguar 2 (linhas CSV) | Jaguar 1 | fork (matriz) |
|---|---|---|---|---|
| OAK-1081_4ce4e3c9 | ok (2970/5/0) | válido (669) | válido | válido |
| OAK-1093_d7f0f180 | ok (2982/4/3) | válido (749) | válido | válido |
| OAK-1096_be44b816 | ok (2993/7/0) | válido (766) | válido | válido |
| OAK-1216_e403e003 | ok (3512/3/4) | válido (623) | válido | válido |
| OAK-1225_3535afe2 | ok (3515/3/4) | válido (637) | válido | válido |
| OAK-1227_117b0a3d | ok (3515/3/4) | válido (595) | válido | válido |
| OAK-3872_c13708e3 | ok (3159/0/1) | válido (256) | válido | válido |
| OAK-3897_94c6c575 | ok (3184/1/2) | válido (2626) | válido | válido |

`dados/validacao_formatos.csv` não foi commitado, conforme o prompt.

# Lote jaguar_w20 (rodada 4): resumo

Lista: `lotes/rodada4/jaguar_w20.txt` (cópia em `lotes/jaguar_w20.txt` para o runner). Branch `jaguar-w20`.
Ferramentas: Maven, Jaguar 2 e Jaguar 1 por bug (`ferramentas/nuvem/rodar_bug_jaguar.sh`), JDK 8.

## Estado por bug

| projeto | bug | módulo | maven | jaguar2 | jaguar1 | testes (run / falhas / erros / pulados) | observação |
|---|---|---|---|---|---|---|---|
| wicket | WICKET-5071_6e794ad0 | wicket-core | ok | ok | ok | 1469 / 21 / 2 / 4 | 7122 linhas no CSV do Jaguar 2; 19274 requisitos no XML do Jaguar 1; referência reproduzida |
| wicket | WICKET-5964_86066852 | wicket-core | ok | ok | ok | 1859 / 1 / 3 / 1 | 3719 linhas no CSV do Jaguar 2; 22409 requisitos no XML do Jaguar 1 |
| wicket | WICKET-5662_9aec4f33 | wicket-spring | falha_build | sem_saida | sem_saida_rc1 | 0 (sem relatório) | 2 correções tentadas, sem sucesso (ver abaixo) |
| wicket | WICKET-5686_8e794fc4 | wicket-spring | falha_build | sem_saida | sem_saida_rc1 | 0 (sem relatório) | 2 correções tentadas, sem sucesso (ver abaixo) |

## Tentativas nos bugs wicket-spring

Causas verificadas nos logs:
1. **Jaguar 2 analisa classes e quebra**: `IllegalArgumentException` do ASM dentro do JaCoCo na JVM de teste. O classpath de teste do `wicket-spring` traz `asm 4.2` (via `cglib 3.1`) e `asm-util/asm-tree 5.0.2`, antigos demais para a API do JaCoCo 0.8.7.
2. **Surefire 2.22.2 forçado quebra**: o plugin 2.22.2 carrega providers `surefire-junit47 2.17`, dando `NoSuchMethodError: SafeThrowable.<init>`. Erro no próprio pipeline (fallback de versão do Surefire), não no bug.

Tentativas (em `tentativas_anteriores/wicket/`, arquivadas sem apagar):
- **tentativa 0** (1ª passada): Surefire do projeto (2.17) → ASM conflitante no Jaguar 2 → fallback para Surefire 2.22.2 → `NoSuchMethodError`. `falha_build`.
- **tentativa 1** (correção): `asm-9.1.jar` prependido ao bootclasspath via `JAVA_TOOL_OPTIONS`, só nesses dois bugs (injetor da main não alterado). O erro do ASM no JaCoCo sumiu; apareceu `NoSuchMethodError: InsnList.iterator()` (asm-tree 5.0.2 do projeto). A passada de testes rodou (24 testes, 2 falhas, 1 erro), mas o Jaguar 2 não gravou saída. Fallback 2.22.2 → mesmo erro de provider. `falha_build`.
- **tentativa 2** (correção): `asm`, `asm-tree`, `asm-commons` e `asm-analysis` 9.1 prependidos ao bootclasspath. Mesmo resultado: `falha_build`, `sem_saida`, `sem_saida_rc1`.

Limite de duas correções atingido. Próximo passo sugerido (fora deste lote): forçar o provider do Surefire junto com a versão (ou não forçar 2.22.2 nesse módulo) e tratar o classpath de ASM dentro do pom de teste, o que exige mexer no injetor e fica para decisão do usuário.

## Problemas do pipeline registrados (não corrigidos neste lote)

Decisão: o injetor (`ferramentas/nuvem/injetar_jaguar2.py`) e o pom de teste na `main` não foram alterados. Os dois problemas abaixo afetam só o módulo `wicket-spring`:

1. **Surefire 2.22.2 forçado** (fallback de `rodar_bug_jaguar.sh`, linha ~121): o plugin 2.22.2 carrega providers `surefire-junit47` 2.17, gerando `NoSuchMethodError: SafeThrowable.<init>`. Afeta **WICKET-5662_9aec4f33** e **WICKET-5686_8e794fc4**.
2. **Classpath de ASM do projeto**: `cglib 3.1` traz `asm 4.2` e `asm-tree/asm-util 5.0.2`, incompatíveis com o JaCoCo 0.8.7 do Jaguar 2 (`IllegalArgumentException` no `ClassVisitor.<init>`). Afeta os mesmos dois bugs. Prepender ASM 9.1 ao bootclasspath removeu esse erro, mas expôs `InsnList.iterator()` do `asm-tree` antigo; prepender também asm-tree/commons/analysis 9.1 não bastou (ver tentativas acima).

Como resolver fica para decisão do usuário: alterar o injetor ou o pom de teste (fora deste lote), ou excluir esses módulos da rodada Jaguar.

## Ambiente

- Maven 3.9.11 (fallback 3.8.8); JDK 8 para build e testes; javac 7 de fallback; usuário `builder`.
- 4 workers, 4 vCPUs, 15 GB RAM. Início do lote: 2026-11-22 04:01 UTC.
- Dados por bug: `result.json`, `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`, `tentativas.txt`, `jaguar2/`, `jaguar1/`.
- Tempo total do lote: ~8 min por bug nos dois que passaram; ~40 s por tentativa falha dos dois wicket-spring.

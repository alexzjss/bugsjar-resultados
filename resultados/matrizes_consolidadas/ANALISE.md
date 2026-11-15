# Análise geral — bugs-dot-jar × Maven / Jaguar 1 / Jaguar 2 (2026-11-04)

Dados em uma pasta só: esta (`matrizes_consolidadas/`). Listagem completa de tudo que foi executado,
inclusive as falhas: [LISTAGEM.md](LISTAGEM.md). Índice dos sucessos: `indice.csv`. Para atualizar depois
que a cobertura avançar: `E:\Documentos\GitHub\jflp\.venv\Scripts\python.exe _tools\consolidar.py`.

## 1. O que existe e de onde veio

| Fonte | Onde | O que tem |
|---|---|---|
| Pipeline PowerShell (28–29/10) | `relatorios_cobertura/` (+ `Run-JaguarBatch.ps1`, `run_all.ps1`) | Maven + Jaguar 1 (`control-flow.xml`) em 122 bugs de 4 projetos, depois amostras dos outros 4; `RELATORIO.md`, `LISTAGEM.md`, `bugs_maven_jaguar.xlsx` |
| JFLP Studio, lotes 1–8 (20–22/10) | `E:\JFLP\home\runs` | testes manuais e de aceitação (MATH-1005, MNG-1205, selftest) |
| JFLP Studio, lote 9 "Cobertura bugs-dot-jar" (31/10 →) | `E:\JFLP\home\jflp.db` + `runs/` | 1162 bugs × 3 etapas; 82 Maven e 74 Jaguar 1 importados do pipeline; 94 Jaguar 2 rodados até 31/10, retomado em 04/11 |
| Pastas soltas em `E:\JFLP` (`acc`, `exp1`, `v03*`, `verif`, `ui-check`, `robustez-*`, `progresso-*`…) | — | homes e testes de desenvolvimento do JFLP; não têm dados de bugs a consolidar |

## 2. O que deu certo (bugs distintos com execução bem-sucedida)

| Projeto | Bugs no lote | Maven | Jaguar 1 | Jaguar 2 |
|---|---:|---:|---:|---:|
| accumulo | 98 | 4 | 3 | 3 |
| camel | 148 | 0 | 1 | 0 |
| commons-math | 148 | 58 | 58 | 11 |
| flink | 70 | 5 | 4 | 4 |
| jackrabbit-oak | 278 | 3 | 2 | 1 |
| logging-log4j2 | 82 | 5 | 2 | 0 |
| maven | 48 | 6 | 4 | 12 |
| wicket | 290 | 2 | 3 | 2 |
| **total** | **1162** | **83** | **77** | **33** |

(números da consolidação de 04/11 22:28; a cobertura continua rodando e acrescenta Jaguar 2.)

- **commons-math** é o único projeto bem coberto: o Jaguar 1 do pipeline achou a linha do patch no
  top-1 em 32 de 57 bugs (top-10 em 43, mediana 1).
- **maven** (MNG): o Jaguar 2 dá certo em todos os 12 tentados, em 1–2 min cada.
- Camel, Wicket, Oak e log4j2 quase não tinham dado até 31/10: falhas de infraestrutura, não do método.

## 3. Por que o Jaguar 2 estava lento (medido no lote 9, 94 bugs)

- 17,8 h de relógio, das quais só **3,0 h** viraram dado.
- **4,7 h** fora do Maven: a cópia do checkout era refeita a cada tentativa (Camel: 79% do tempo;
  cada tentativa ≈ 150 s de relógio para 30 s de Maven).
- **~10 h** em tentativas que não podiam mudar o resultado: até 8 tentativas por bug, e quando a falha era
  no reactor (POMs originais), as seguintes só mexiam no `jaguar2-pom.xml` ou na versão do Surefire.
- Bugs que dão certo: no MATH-1045, de 14 min de Maven, 5,4 min são testes; o resto é o próprio Jaguar 2
  (listener por teste + reanálise dos `.class` a cada teste). Isso **não** foi alterado (o Jaguar 2 é
  usado como está).

### Famílias de falha encontradas nos logs

| Família | Projetos | Erro | Correção nova |
|---|---|---|---|
| JUnit de produção forçado para `test` | Wicket 1.x | `package junit.framework does not exist` | `junit4` mantém o escopo compile |
| javac 8/11 estrito | Camel, Wicket, Flink | `Source option 5 is no longer supported`, inferência de genéricos | `javac7` (Maven e Surefire no JDK 8, javac do JDK 7) |
| ASM antigo | log4j2 | `ClassProbesVisitor has interface ClassVisitor as super class` | `asm-shadow` (tira o `cglib-full` do classpath de teste) |
| maven-scr-plugin 1.9 | Oak | `AnnotationProcessor is not an ImageIO SPI class` | `scr-jdk7` (reactor no JDK 7 + Maven 3.6.3) |
| RAT 0.10 / jdk.tools | Flink | `Too many files with unapproved license` / `tools.jar` no JDK 11 | `rat-flags`; jdk.tools → JDK 8 |
| exec .sh / sortpom | Accumulo | `generate-thrift.sh` no Windows / `jaguar2-pom.xml is not sorted` | `exec-skip`, `sortpom-warn` |

## 4. O que mudou no JFLP (ramo `perf/jaguar2-cobertura`)

1. Uma cópia de trabalho por execução, restaurada no lugar entre tentativas (sem copytree).
2. Poda de tentativas que não mudam nada (reactor com mesmo JDK/Maven/flags; só versão do Surefire antes
   dos testes); as podadas não gastam o limite de tentativas.
3. As correções da tabela acima, cada uma acionada pelo diagnóstico; JDK 7 registrado no `config.toml`.

Primeiros bugs refeitos (antes → depois):

| Bug | Antes | Depois |
|---|---|---|
| FLINK-1133_02c08456 | compilacao_falhou, 868 s, 8 tentativas | **ok**, 188 s, 2 tentativas |
| WICKET-128_7e1000dd | falhou, 650 s, 8 tentativas | **ok**, 203 s, 1 tentativa |
| ACCUMULO-1044_ea2f9856 | falhou, 366 s, 8 tentativas | **ok**, 176 s, 2 tentativas |

## 5. Pendências e riscos

- **Disco**: E: tem ~216 GB livres; os ~1100 Jaguar 2 restantes (≈ 30 MB por execução, sobretudo o
  `jacoco.exec`) cabem com folga. A cobertura pausa sozinha abaixo de 5 GB.
- Wicket muito antigo (ex.: WICKET-1677) ainda falha com o javac 7; precisaria de JDK 6 ou do compilador
  Eclipse.
- A busca automática monta as candidatas só a partir do diagnóstico da 1ª tentativa; encadear o
  diagnóstico de tentativas posteriores (ex.: Flink: RAT e depois javac 7) é a próxima melhoria.
- JDK 17 não instalado: a candidata "JDK 17" é ignorada (sem custo de tempo).
- Enquanto a fila roda pela linha de comando, abrir a interface do JFLP Studio mostra "outra instância";
  para trocar, encerre o processo `python -m sbfl batch run` e abra o app (a fila continua de onde parou).

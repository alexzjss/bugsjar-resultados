# Instruções para executar um lote na nuvem

Você está numa sessão de nuvem ligada a este repositório (`alexzjss/bugsjar-resultados`). O usuário pede algo como
"rode o lote `lote1`". Siga estes passos sem pedir confirmação; só pare se algo impedir o lote inteiro.

## 1. Preparar o ambiente

```bash
sudo apt-get update && sudo apt-get install -y openjdk-8-jdk-headless maven python3   # sem sudo se já for root
java -version; mvn -v; nproc; free -g
```

- Use **JDK 8** (é o que a referência e as rodadas locais usaram). O download direto do Adoptium foi bloqueado pelo
  proxy no piloto; o `openjdk-8` do apt funcionou.
- Se o `mvn` do apt for antigo (< 3.6), baixe o Maven 3.9 do Maven Central
  (`https://repo1.maven.org/maven2/org/apache/maven/apache-maven/3.9.11/apache-maven-3.9.11-bin.tar.gz`).

## 2. Testar com um bug antes do lote

```bash
git checkout -b <lote>            # ex.: lote1 (se a branch já existir no remoto: git checkout <lote>)
bash ferramentas/nuvem/rodar_bug.sh teste commons-math bugs-dot-jar_MATH-723_1352a70f .
cat resultados/nuvem/teste/commons-math/bugs-dot-jar_MATH-723_1352a70f/result.json
rm -rf resultados/nuvem/teste
```

O piloto mediu esse bug com 3197 testes e 2 falhas em ~36 s. Se o script der erro, **corrija o script**
(`ferramentas/nuvem/`), registre a correção no commit e siga.

## 3. Rodar o lote

```bash
nohup bash ferramentas/nuvem/rodar_lote.sh <lote> > /tmp/<lote>.out 2>&1 &
```

- Lê `lotes/<lote>.txt` (linhas `projeto bug modulos`; `.` = raiz).
- Workers: um por CPU, limitado a 1 por 3 GB de RAM disponível. Para forçar: `rodar_lote.sh <lote> 4`.
  Com 4 vCPUs/15 GB o piloto rodou bem; mais workers que CPUs só deixam tudo mais lento.
- Cada bug: `git clone --depth 1 --branch <bug>`, `mvn test` (com `-pl <módulo> -am` quando há módulo), timeout de
  25 min (`TIMEOUT_S`), clone apagado no fim.
- **Retomável**: bug com `result.json` é pulado. Se a sessão cair, rode o mesmo comando de novo.
- A cada 10 min (`SALVAR_S`) faz commit e `git push` dos resultados na branch atual. Falhas de push vão para
  `resultados/nuvem/<lote>/push_falhas.log`; se aparecerem, resolva (ex.: `git pull --rebase`) e faça o push à mão.

Acompanhe com `tail /tmp/<lote>.out`, `wc -l resultados/nuvem/<lote>/resultados.csv` e `git log --oneline | head`.
Mande ao usuário uma mensagem curta de progresso a cada ~40 bugs (quantos ok, falhas, ritmo em bugs/hora).

## 4. O que fica gravado (dados completos)

`resultados/nuvem/<lote>/`
- `resultados.csv` - uma linha por bug (`;`): status, tempos, testes, falhas, erros, comparação com a referência.
- `ambiente.txt` - CPUs, RAM, java, maven, início e fim. `RESUMO.md` - tabelas por projeto (gerado no fim).
- `<projeto>/<bug>/`
  - `result.json` - tudo do bug: status, testes falhando, testes falhando na referência, ausentes, extras, versões.
  - `maven.log.gz` - log **completo** do Maven.
  - `tests.tsv` - um teste por linha (`módulo, classe, método, P/F/E/S, segundos`).
  - `surefire-reports.tar.gz` - todos os relatórios do Surefire.
  - `ref_test-results.txt.gz` - log da referência do dataset; `developer-patch.diff`; `checkout.log`.

Status: `ok` (BUILD SUCCESS e testes rodaram), `sem_testes`, `falha_build`, `timeout`, `checkout_falhou`.

## 5. Ao terminar

1. Confira que `RESUMO.md` foi gerado e que todos os bugs da lista têm `result.json`.
   Bugs faltando: rode `rodar_lote.sh` de novo (ele só faz os que faltam).
2. Atualize o estado geral: `python3 ferramentas/consolidacao/estado_bugs.py`.
3. Commit e push final. **Não** faça merge na `main`; o usuário revisa a branch.
4. Mensagem final ao usuário: a tabela do `RESUMO.md`, tempo de relógio, bugs/hora, a lista de falhas com a causa,
   e um parágrafo comparando com a estimativa local que estiver no prompt. Diga o nome da branch.

## Rodada Jaguar (Jaguar 2 + Jaguar 1): lotes `jaguar_jNN`

Prompt: [prompts/jaguar_frentes.md](prompts/jaguar_frentes.md) (branch `jaguar-jNN`, grava só em
`resultados/nuvem/jaguar_jNN/`); no fim, [prompts/jaguar_consolidar.md](prompts/jaguar_consolidar.md). Resumo: `bash ferramentas/nuvem/preparar_jaguar.sh` e
`nohup bash ferramentas/nuvem/rodar_lote_jaguar.sh jaguar_jNN 3 > /tmp/jaguar_jNN.out 2>&1 &`.

Por bug (`ferramentas/nuvem/rodar_bug_jaguar.sh`), um clone e uma compilação:
1. `help:effective-pom` do módulo e `injetar_jaguar2.py` no `pom.xml` do módulo (diff em `jaguar2/pom.diff`):
   dependências `br.usp.each.saeg:jaguar2-*:0.0.2`; agente `ferramentas/jaguar2/org.jacoco.agent-0.8.7-runtime.jar`
   direto no `argLine` (mais o `argLine` efetivo do projeto) com `-Djaguar2.classesDirs=<módulo>/target/classes`
   (sem essa propriedade o Jaguar 2 não analisa nenhuma classe); listener `JaguarJUnitRunListener`; configuração
   efetiva do Surefire copiada com `combine.self="override"` e forçada para **uma JVM, testes em sequência**
   (com vários forks cada JVM sobrescreve o `target/jaguar2.csv` da outra); JUnit < 4 vira 4.12 (o provider junit3
   ignora listeners); Surefire < 2.9 vira 2.22.2 (o 2.7.2 ignora o listener).
2. `mvn test dependency:build-classpath` no JDK 8, com as mesmas flags e fallbacks do Maven puro (Maven 3.8, javac 7)
   e `-pl <mod> -am -DskipTests` (o pom do módulo tem `skipTests=false`: só o módulo-alvo roda testes). Se os testes
   rodaram e não saiu `jaguar2.csv`, ou o Surefire quebrou com o listener, repete com o Surefire 2.22.2.
3. Jaguar 1: `ferramentas/jaguar1/jaguar-core-1.0.0-jar-with-dependencies.jar` (`JaguarRunner`) com o
   `jacocoagent.jar` (0.7.6) em `tcpserver`, porta própria por worker (`-Djaguar.port`), sobre `target/classes` e
   `target/test-classes`, rodando as classes de teste que o Surefire executou, com o classpath do
   `dependency:build-classpath`. Heurística padrão (Tarantula), saída `.jaguar/control-flow-N.xml`.

Os dois Jaguars são bytecode Java 6/7: tudo roda no JDK 8, como o Maven puro (não use o JDK 11 do artigo, que quebra
os projetos antigos). Maven e Jaguar 1 rodam como o usuário `builder` (`BUILD_USER`).

`resultados/nuvem/jaguar_jNN/<projeto>/<bug>/`: `result.json` (`status` do Maven, `jaguar2`, `jaguar1`, testes,
falhas, linhas do CSV, requisitos do XML, injeção), `maven.log.gz`, `tests.tsv`, `surefire-reports.tar.gz`,
`tentativas.txt`, `jaguar2/{jaguar2.csv,jaguar2.xml,jacoco.exec,pom.diff,injecao.jsonl,effective-pom.xml.gz}`,
`jaguar1/{control-flow-1.xml,jaguar1_1.log.gz,testes1.txt,classpath1.txt,comando1.txt}`; arquivos de 1 MB ou mais
vão em `.gz`. Status do Jaguar: `ok`, `sem_saida` (testes rodaram, nada gravado), `falha_build`, `timeout`,
`sem_testes`, `sem_classes`, `sem_saida_rcN` (Jaguar 1 saiu com código N sem XML).

O Maven desta rodada tem o agente do JaCoCo e uma JVM só: as contagens de testes falhando servem para conferir a
rodada, a comparação oficial é com o Maven puro (`dados/estado_bugs.csv`, colunas `jaguar2_nuvem`, `jaguar1_nuvem`).
Lotes gerados por `ferramentas/consolidacao/gerar_lotes_jaguar.py 20` (bugs com `maven_melhor=ok`).

Referências antigas: JFLP Studio em `resultados/jflp_studio/runs/<projeto>/<bug>/<data>-jaguar2/`, pipeline
PowerShell em `ferramentas/pipeline_powershell/run_bug2.ps1`.

## Rodada j2fork (fork c3nt4ur1 do Jaguar 2, matriz de cobertura): lotes `j2fork_fNN`

Prompt: [prompts/j2fork_frentes.md](prompts/j2fork_frentes.md) (branch `j2fork-fNN`, grava só em `resultados/nuvem/j2fork_fNN/`);
no fim, [prompts/j2fork_consolidar.md](prompts/j2fork_consolidar.md). Resumo: `bash ferramentas/nuvem/preparar_jaguar.sh` e
`nohup bash ferramentas/nuvem/rodar_lote_j2fork.sh j2fork_fNN 3 > /tmp/j2fork_fNN.out 2>&1 &`. Todos os 1158 bugs, 20 frentes
(`ferramentas/consolidacao/gerar_lotes_j2fork.py`).

- Ferramenta: `github.com/c3nt4ur1/jaguar2` commit 6e1d2f7, compilado com JDK 8 e bytecode 1.6 (o pom do fork mira Java 11) como
  `0.0.3-c3nt4ur1`, em `ferramentas/jaguar2_fork/m2` (reconstruir: `ferramentas/jaguar2_fork/construir.sh`). Código do fork sem alteração.
- Igual à rodada Jaguar (`rodar_bug_j2fork.sh` é o `rodar_bug_jaguar.sh` sem Jaguar 1): pom efetivo, injeção em `injetar_jaguar2.py`
  (`--jaguar2-versao 0.0.3-c3nt4ur1 --helper`), uma JVM, testes em sequência, mesmos fallbacks.
- Saída nova: `jaguar2/coverageMatrix.txt[.gz]`: uma linha por teste, uma coluna por linha de código (0/1), `+` passou / `-` falhou no fim
  da linha. O fork não grava nomes de teste nem colunas; o `MatrizListener` (auxiliar, `ferramentas/jaguar2_fork/helper`) grava
  `coverageMatrix.testes.txt` (`P|F<TAB>teste`, mesma ordem das linhas) e `coverageMatrix.colunas.txt` (`classe:linha`, mesma ordem das colunas).
  `result.json` traz `matriz_consistente_com_nomes_e_colunas` (nº de nomes = linhas e de colunas = colunas). Arquivos > 90 MB (.gz) são
  cortados em `.gz.parteNN`.
- Status por bug: `status` (Maven), `jaguar2` (CSV do listener) e `matriz` (`ok`, `sem_matriz`, `timeout`, `falha_build`, `sem_testes`).
- Custo: o fork reanalisa todas as classes a cada teste: ~9x o tempo do Jaguar 2 anterior (piloto MATH-723: 412 s contra 48 s). Timeout 5 h.
  Piloto: `resultados/nuvem/teste_j2fork/`.

## Rodada de correção: lotes `lote1_cNN`, `jaguar_cNN`, `j2fork_cNN` (e `_cmNN`, de memória)

Plano: [prompts/correcao_plano.md](prompts/correcao_plano.md); prompt: [prompts/correcao_frentes.md](prompts/correcao_frentes.md) (branch `corr-<lote>`, grava só em
`resultados/nuvem/<lote>/`). Os scripts de bug agora têm: passo 5 (ASM 9.1 no `-Xbootclasspath/a` do `argLine` quando há conflito de ASM), passo 6 (`-Xmx`,
`XMX_INICIAL=6g` para os lotes `_cm`, com 1 worker), `ajustes_bug.sh` (`-Djackrabbit.version=<release>` no oak), SMTP do log4j2 também no Jaguar e para o módulo
`core`, escopo efetivo do junit no injetor. **Não edite `rodar_bug_*.sh` com lote rodando** (o bash lê o script aos poucos). Validação de conteúdo:
`python3 ferramentas/consolidacao/validar_formatos.py` (não confie no campo `status`).

**Camel 2.6 (`ajustes_bug.sh`, bloco "camel 2.6", lote `lote1_c90`, investigação em `resultados/nuvem/investigar_camel/NOTAS.md`).**
Dois problemas de POM nos bugs Camel: (1) o `spring-context` do camel-core vem com `<exclusion>` de `spring-beans`, então o
`InitializingBean` some do classpath de compilação (`cannot access InitializingBean`); o ajuste tira só essa exclusão.
(2) os componentes referenciam o pai `camel-parent:2.6-SNAPSHOT` sem `<relativePath>` e o pai não existe em repositório
(`Non-resolvable parent POM`); o ajuste põe `<relativePath>` para `parent/pom.xml`. Trocar a versão do Spring por `-D` não resolve.

## Ajuste do camel-core (Maven): `ferramentas/nuvem/ajustes_bug.sh`

Camel 2.6-2.8 (`camel-core`, lista `lotes/investigar_camel_maven_b.txt`) não compilava com `cannot access InitializingBean`:
o `spring-aop` que traz o `spring-beans` está em escopo `test`, então o javac não o vê. O ajuste declara `spring-beans`
(`${spring-version}`, escopo compile) no `camel-core/pom.xml` antes do `spring-context`. Só age quando o padrão aparece.
Trocar a versão do Spring por `-D` não resolve. Detalhes e testes: `resultados/nuvem/investigar_camel/NOTAS.md`.
Os 56 erros extras de alguns bugs (JAXB do JDK 8, "two properties of the same name") não são deste ajuste.

## Jaguar 2 `sem_saida` (jaguar2.csv vazio): causas e passos 7-9 (2026-12-05)

Detalhe por bug em [resultados/nuvem/corr3_semsaida/CAUSAS.md](resultados/nuvem/corr3_semsaida/CAUSAS.md) (lotes `corr3_semsaida` e `corr3_semsaida_fork`, branch `corr3-semsaida`).
Regra: o Jaguar 2 só grava linhas cobertas por teste **que falha**; CSV vazio = nenhum teste que falha cobriu `target/classes` do módulo (o `jacoco.exec` do fim da JVM
não serve de prova: só tem a cobertura depois do último `reset()`). Causas achadas e passos novos em `rodar_bug_jaguar.sh` e `rodar_bug_j2fork.sh` (só rodam quando o CSV sai vazio):
- **7**: conflito de ASM que só aparece depois do passo 6 (`-Xmx`): repete com ASM 9.1 + mesmo `-Xmx` (FLINK-1705).
- **8**: PowerMock (`MockClassLoader` define classes sem CodeSource; o agente não as instrumenta): agente com `inclnolocationclasses=true` (`injetar_jaguar2.py --agent-opts`).
  Classes de `@PrepareForTest` ficam sem cobertura casada (o PowerMock reescreve os bytes, ID do JaCoCo não bate): ACCUMULO-3383 sai com CSV sem a classe do patch.
- **9**: fixture estática montada no `@Before` do 1º teste da classe (oak-upgrade, `AbstractRepositoryUpgradeTest`): a cópia de trabalho refaz a fixture a cada teste (`alteracoes.txt`).
- Sem correção: falha só em `@BeforeClass`/nível de classe (ACCUMULO-1544): não há teste que falha para o Jaguar 2.
Diagnóstico: espião `RunListener` que chama `getExecutionData(false)` a cada teste (listener antes do Jaguar) e `Analyzer` do JaCoCo sobre o `.exec`.

## Jaguar 1 travado no accumulo: `ACCUMULO_HOME` do Surefire (branch `corr4-j1accumulo`, lote `jaguar_c97`)

12 bugs do accumulo (`lotes/investigar_j1accumulo.txt`) davam `timeout` no Jaguar 1 mesmo com `J1_TIMEOUT_S=10800`. **Causa raiz**: o `pom.xml` do accumulo
define `ACCUMULO_HOME=../..` em `<environmentVariables>` do Surefire; o Maven passa isso ao JVM dos testes, mas o Jaguar 1 roda o `JaguarRunner` direto, sem a variável.
Sem ela o `AccumuloClassLoader` (módulo `start`) monitora o diretório `/lib/ext`, que não existe; o `AccumuloFilesystemAlterationMonitor` (commons-jci) morre com
`NullPointerException` em `listFiles` antes do 1º `onStop`, e o primeiro teste que carrega classe pelo `AccumuloClassLoader` (jstack: `main` em
`Listener.waitForFirstCall`, ex.: `IterUtilTest.test1`) espera para sempre. Confirmado isolando: mesma linha de comando, sem a variável trava aos 65 testes (timeout 120 s), com
`ACCUMULO_HOME=../..` termina em 26 s com 248 testes e gera o XML.
**Correção real** (não é contorno, ninguém é excluído): `ferramentas/nuvem/env_surefire.py` lê o `<environmentVariables>` do módulo no pom efetivo e o passo do Jaguar 1 em
`rodar_bug_jaguar.sh` roda `env NOME=VALOR java ...` (registrado em `jaguar1/ambienteN.txt` e `comandoN.txt`). Vale para qualquer projeto cujo Surefire defina variáveis.
Resultado: os 12 bugs com Jaguar 1 `ok` em 30-34 s cada, sem NPE e sem teste excluído (`resultados/nuvem/jaguar_c97/`). Não foi preciso o watchdog.

## Mapa do repositório

| pasta | o que é |
|---|---|
| `dados/` | índices para filtrar bugs: `estado_bugs.csv` (estado por bug e ferramenta), `catalogo_bugs.jsonl` |
| `lotes/` | listas de bugs prontas para rodar |
| `prompts/` | prompts que o usuário manda (pelo celular) e o histórico deles |
| `ferramentas/nuvem/` | scripts Linux para a nuvem (`rodar_lote.sh`, `rodar_bug.sh`, ...) |
| `ferramentas/maven_lotes/` etc. | ferramentas originais do PC (Windows), para referência |
| `resultados/` | todas as saídas, por origem (veja o `README.md`) |

## Oak: `jackrabbit-jcr-tests` com versão SNAPSHOT fixa no oak-jcr (`ajustes_bug.sh`, branch `corr3-oakjcr`)

Lote `lotes/investigar_oakjcr.txt` (OAK-4166, OAK-4300, OAK-4351, OAK-4359) falhava em todas as ferramentas com `Could not resolve dependencies ... jackrabbit-jcr-tests:jar:2.13.0-SNAPSHOT`.
Causa: `oak-jcr/pom.xml` declara essa dependência com `<version>2.13.0-SNAPSHOT</version>` **literal** (comentário OAK-3858), não por `${jackrabbit.version}` (que vale 2.12.1),
então o `-Djackrabbit.version` do primeiro bloco não pega. A release 2.13.0 existe no Central. Correção mínima: o bloco novo do `ajustes_bug.sh` reescreve, nos poms, só a
`<version>X-SNAPSHOT</version>` de dependências `org.apache.jackrabbit:jackrabbit-*` para `X` e registra em `alteracoes.txt`. Código do bug intacto. Não apareceu outro SNAPSHOT do Jackrabbit atrás deste.
Resultados (Maven, Jaguar 2 + Jaguar 1, fork): `resultados/nuvem/corr3_oakjcr/{maven,jaguar2,j2fork}/`. Os 4 bugs ficam `ok` e falham exatamente nos testes da referência.

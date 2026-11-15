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

## Jaguar (opcional, só se o prompt pedir)

- **Jaguar 2** está no Maven Central (`br.usp.each.saeg:jaguar2-*:0.0.2`). O JFLP Studio rodava assim: injeta as
  dependências e a configuração do Surefire no `pom.xml` e roda `mvn clean test -Dtest=<testes>`. Exemplos reais do
  pom modificado e do comando em `resultados/jflp_studio/runs/<projeto>/<bug>/<data>-jaguar2/{pom/jaguar2-pom.diff,command.txt}`.
  Saídas esperadas: `jaguar2.csv`, `jaguar2.xml`, `jacoco.exec`.
- **Jaguar 1**: jars em `ferramentas/jaguar1/`. O comando que o pipeline PowerShell usava está em
  `ferramentas/pipeline_powershell/run_bug2.ps1` (`JaguarRunner` com o agente `jacocoagent.jar` em modo `tcpserver`).
- Grave as saídas do Jaguar junto do bug: `resultados/nuvem/<lote>/<projeto>/<bug>/jaguar2/`.

## Mapa do repositório

| pasta | o que é |
|---|---|
| `dados/` | índices para filtrar bugs: `estado_bugs.csv` (estado por bug e ferramenta), `catalogo_bugs.jsonl` |
| `lotes/` | listas de bugs prontas para rodar |
| `prompts/` | prompts que o usuário manda (pelo celular) e o histórico deles |
| `ferramentas/nuvem/` | scripts Linux para a nuvem (`rodar_lote.sh`, `rodar_bug.sh`, ...) |
| `ferramentas/maven_lotes/` etc. | ferramentas originais do PC (Windows), para referência |
| `resultados/` | todas as saídas, por origem (veja o `README.md`) |

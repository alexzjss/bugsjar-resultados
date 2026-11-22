# Lote jaguar_b09 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:19:13+00:00
workers=1
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33625 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33625 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:19:33+00:00
```

Tempo de relógio: 0.01 h; 2 bugs; 360.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 1 | 0 | 0 | 1 | 0 | 0 | 2.6 | 0.04 |
| wicket | 1 | 0 | 0 | 0 | 0 | 0 | 0.3 | 0.01 |
| **total** | **2** | **0** | **0** | **1** | **0** | **0** | **1.5** | **0.05** |

## Status por ferramenta

- status: falha_build 2
- jaguar2: sem_saida 1, falha_build 1
- jaguar1: ok 1, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-2337_36a41358` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

## Causas exatas (conferidas nos logs)

- **ACCUMULO-3077** (`server/base,server/tserver,test`), maven=falha_build, jaguar2=sem_saida, jaguar1=ok.
  Os testes de `server/base` e `server/tserver` rodaram (280 testes, 277 passaram, 0 falhas, 0 erros, 3 pulados).
  O `rc=1` vem do módulo `test`: `Could not resolve dependencies for project org.apache.accumulo:accumulo-test:jar:1.7.0-SNAPSHOT`,
  `accumulo-native:tar.gz:1.7.0-SNAPSHOT` não encontrado em `apache-snapshots-https` (o artefato só existe após `package`,
  e `mvn test` não o gera no reator). Não é o injetor. Jaguar 2 `sem_saida`: o pom efetivo não tem o projeto
  `accumulo-server-base` (`efetivo_erro` no `injecao.jsonl`). Não repeti.
- **WICKET-2337** (`wicket`), maven=falha_build, jaguar2=falha_build, jaguar1=sem_classes.
  1ª tentativa: `package junit.framework does not exist` em `src/main` (injetor trocava JUnit 3.8.1 por 4.12; o junit do
  pai é `provided`, e `src/main` usa `junit.framework`). Corrigido em `c4eb2a3e6`.
  2ª tentativa: mesmo erro, porque o injetor checava o escopo só do pom do módulo (o módulo herda o junit do pai). Corrigido
  em `7bdf6981b` (escopo do pom efetivo).
  3ª tentativa: o injetor ainda inseria junit de escopo `test` quando o módulo não declara junit, o que tira o junit
  do classpath de `src/main`. Corrigido em `6ef256977`: checa o escopo antes de qualquer inserção.
  Não rodei de novo: o limite de 2 tentativas por bug foi atingido (esta última correção não foi testada).
  O resultado de `result.json` acima é da 3ª tentativa (com a correção anterior à `6ef256977`).
  Para testar: apagar `resultados/nuvem/jaguar_b09/wicket/bugs-dot-jar_WICKET-2337_36a41358` e a linha do wicket em
  `resultados.csv`, e rodar `rodar_lote_jaguar.sh jaguar_b09 1`.

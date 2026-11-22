# Lote jaguar_u16 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:59:34+00:00
workers=3
nproc=4
Mem:              15           0          11           0           4          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33903 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=33903 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T12:02:30+00:00
```

Tempo de relógio: 0.05 h; 8 bugs; 163.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| flink | 2 | 2 | 2 | 2 | 2 | 0 | 2.5 | 0.08 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 0 | 2.3 | 0.08 |
| logging-log4j2 | 4 | 4 | 4 | 4 | 4 | 1 | 2.8 | 0.19 |
| **total** | **8** | **8** | **8** | **8** | **8** | **1** | **2.6** | **0.35** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok


## Diagnóstico e correções (branch jaguar-u16)

Causa dos `sem_saida` do Jaguar 2 (testes rodaram, `jaguar2.csv` vazio): o listener do Jaguar 2 analisa as classes
com o JaCoCo 0.8.7 no próprio classpath de teste, e o analisador falhava em `testRunFinished` por causa de **ASM antigo
transitivo do projeto**. Havia duas formas do mesmo problema:
- `org.ow2.asm:asm-all 5.0.4` (flink, e `asm-debug-all 4.1` em oak): o JaCoCo chama `ClassVisitor` com a constante ASM9 e
  o ASM 5 lança `IllegalArgumentException` em `ClassVisitor.<init>`;
- `asm:asm 3.3.1` (log4j): no ASM 3 `ClassVisitor` é interface, e o JaCoCo falha com
  `has interface org.objectweb.asm.ClassVisitor as super class`.
O fork do Surefire morre nesse ponto e o CSV não é gravado. Trocar o Surefire (2.22.2) não resolve, porque o conflito é de ASM.

Correção testada (ferramentas/nuvem/injetar_jaguar2.py, commits 0b9fa5d4d, 01a0c9d1a, 6736a646b):
1. Dependências `org.ow2.asm:asm`, `asm-commons`, `asm-tree`, `asm-analysis` 9.1 em `test` no pom do módulo (quando o
   módulo não as declara).
2. `classpathDependencyExcludes` do Surefire com `ASM_ANTIGOS` (`org.ow2.asm:asm-all`, `org.ow2.asm:asm-debug-all`,
   `asm:asm`, `asm:asm-commons`, `asm:asm-tree`, `asm:asm-analysis`, `asm:asm-util`), para o ASM antigo sair do classpath de teste.
Validada no FLINK-2800 (jaguar2 ok). Os bugs com `sem_saida` foram refeitos depois dessa correção.

Incidente registrado: uma edição do injetor feita com o lote rodando deixou a constante `ASM_ANTIGOS` sem definição
por alguns segundos; o OAK-1614 caiu nessa janela (injeção falhou, módulo rodou sem testes: `sem_testes`). Foi refeito.
Os bugs refeitos foram: OAK-4066, OAK-1614, LOG4J2-523 e LOG4J2-763. A tabela e a contagem acima são da execução de refação,
mas o `resultados.csv` tem as 8 linhas finais.

# Lote jaguar_u06 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T11:44:21+00:00
workers=3
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32987 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32987 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T11:56:40+00:00
```

Tempo de relógio: 0.21 h; 9 bugs; 43.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 3 | 3 | 3 | 3 | 3 | 1 | 2.5 | 0.12 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 1 | 4.0 | 0.13 |
| logging-log4j2 | 3 | 3 | 3 | 3 | 3 | 1 | 6.2 | 0.31 |
| wicket | 1 | 1 | 1 | 1 | 1 | 1 | 2.3 | 0.04 |
| **total** | **9** | **9** | **9** | **9** | **9** | **4** | **4.0** | **0.60** |

## Status por ferramenta

- status: ok 9
- jaguar2: ok 9
- jaguar1: ok 9

## Bugs em que algum Jaguar não deu ok


## Diagnóstico do sem_saida e correções (branch jaguar-u06)

**Causa do sem_saida (Jaguar 2).** Nos bugs das rodadas anteriores, o fork do Surefire morreu ao carregar o listener:
`class org.jacoco.core.internal.flow.ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class`.
O classpath de teste do projeto traz um ASM antigo (asm 3.1 no accumulo, asm-debug-all 4.1 no oak, org.eclipse.persistence.asm no log4j2) antes do ASM 9.1 que o JaCoCo 0.8.7 exige. Sem o fork, o listener não grava o `jaguar2.csv`.

**Correção 1 (testada, commit `d6baf3edc` e `c7a6ce97f`... ver log):** `injetar_jaguar2.py --bootcp` põe o ASM 9.1 no `-Xbootclasspath/a` da JVM de teste; `rodar_bug_jaguar.sh` copia os jars de `ferramentas/jaguar2/asm-9.1/`. Testada em ACCUMULO-2520: jaguar2 ok com 32 linhas no CSV, na 1ª tentativa. Válida para os 8 bugs desta frente que deram ok.

**Correção 2 (testada, commit `c7a6ce97f`):** WICKET-2281 falhava em `falha_build` (`package junit.framework does not exist` nas classes principais). A injeção criava um junit de escopo `test`, que sobrescrevia o junit `provided` herdado do pai (efetivo). Agora a dependência criada usa o escopo do pom efetivo. A correção só muda a injeção quando o junit efetivo é < 4; nos outros 8 bugs da frente o junit é 4.10–4.12, então a injeção deles não muda. A 1ª tentativa do WICKET foi retirada do repositório e refeita; a nova deu ok/ok/ok (4714 linhas no CSV).

**Ressalva.** O ASM 9.1 no bootclasspath afeta qualquer código do projeto que use a API do ASM 3 diretamente. Nenhum dos 9 bugs mostrou isso, mas um caso futuro pode aparecer como falha de teste nova. Não foi testado em outros projetos.

**Contagem final:** maven ok 9; jaguar2 ok 9; jaguar1 ok 9. Tentativas: 1 bug (WICKET-2281) com 2 rodadas; os demais com 1.

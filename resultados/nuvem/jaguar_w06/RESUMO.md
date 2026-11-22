# Lote jaguar_w06 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T14:10:57+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40999 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=40999 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T16:09:57+00:00
```

Tempo de relógio: 1.98 h; 8 bugs; 4.0 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 5 | 5 | 5 | 0 | 0 | 2 | 30.9 | 2.58 |
| camel | 3 | 3 | 3 | 3 | 3 | 3 | 52.9 | 2.64 |
| **total** | **8** | **8** | **8** | **3** | **3** | **5** | **39.1** | **5.22** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: sem_saida_rc143 5, ok 3

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-633_8dad5e0f` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-776_dc9f23d9` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-795_9453bcfa` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-821_a450ac2f` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-907_4aeaeb2a` maven=ok jaguar2=ok jaguar1=sem_saida_rc143: [ERROR] There are test failures.

## Notas da execução (intervenções manuais)

Esta é a 3ª tentativa da frente w06 (as anteriores pararam no meio do lote). Esta execução completou os 8 bugs da lista (`lotes/rodada4/jaguar_w06.txt`).
Maven e Jaguar 2 deram `ok` nos 8. O Jaguar 1 deu `ok` só nos 3 bugs CAMEL.

1. **Jaguar 1 dos bugs ACCUMULO travou e foi encerrado à mão (5 bugs).** Os processos `JaguarRunner` de
   ACCUMULO-633, 776, 795, 821 e 907 ficaram com CPU ~0% por ~29 min. Thread dump da thread `main`: presa em
   `AccumuloClassLoader$Listener.waitForFirstCall`, chamada pelo teste do shell do Accumulo
   (`ShellPluginConfigurationCommand` / `ScanCommand`). A thread de monitoramento de arquivos do Accumulo
   (`AccumuloFilesystemAlterationMonitor`) morreu com `NullPointerException` em
   `FilesystemAlterationObserverImpl.listFiles` (log em `jaguar1/jaguar1_1.log`), e o listener nunca é notificado.
   Encerrei **apenas** os PIDs desses `java` (não usei `pkill` amplo). O script registrou
   `sem_saida_rc143` (código 143 = SIGTERM). **Isso não é um resultado do Jaguar 1 para esses bugs**: o
   status é consequência do encerramento manual. O timeout do script (3600 s) não teria sido atingido até
   ~1 h por bug. Não houve ajuste no injetor nem no pom; o travamento é do teste sob o Jaguar 1 com o classpath
   atual. Para uma rodada útil do Jaguar 1 nesses 5 bugs é preciso isolar o teste do shell do Accumulo (excluí-lo
   do JaguarRunner) ou aumentar o cuidado com o monitor; não foi feito aqui.
2. **Corrida ao copiar as ferramentas para `/tmp/jaguar_tools`.** Os 3 workers iniciais copiaram os mesmos
   arquivos ao mesmo tempo; o `cp` acusou `File exists` em `org.jacoco.agent-0.8.7-runtime.jar` e
   `settings_nuvem.xml`. Os arquivos que ficaram têm os tamanhos esperados e o marcador `ok` existe. Não afetou
   os resultados do Maven e do Jaguar 2 (`ok` em todos).
3. **Commits parciais manuais.** Além do commit automático do script, fiz commits de `resultados/nuvem/jaguar_w06/`
   no meio do lote (`fade673f6`, `c6003ecc4`, `5aef5563f`, `bc84cdb79`) para atender ao gancho de
   alterações não commitadas. Nenhum dado foi reescrito; o conteúdo final é o do último commit.
4. **Nenhum ajuste local no código** (injetor, pom, scripts) foi necessário. Nenhum bug precisou de nova tentativa.

Como os resultados saem: ver `resultados.csv` nesta pasta e `<projeto>/<bug>/result.json`.

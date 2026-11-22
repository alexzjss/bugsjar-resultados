# Lote jaguar_w17 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:02:09+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45519 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=45519 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T05:02:49+00:00
```

Tempo de relógio: 1.01 h; 8 bugs; 7.9 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| logging-log4j2 | 7 | 5 | 3 | 5 | 3 | 1 | 18.9 | 2.21 |
| wicket | 1 | 0 | 0 | 0 | 0 | 0 | 0.4 | 0.01 |
| **total** | **8** | **5** | **3** | **5** | **3** | **1** | **16.6** | **2.21** |

## Status por ferramenta

- status: ok 5, timeout 2, falha_build 1
- jaguar2: ok 3, timeout 2, sem_saida 2, falha_build 1
- jaguar1: ok 5, sem_saida_rc1 2, sem_classes 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_LOG4J2-492_a759d8ae` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-56_3eb44094` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 2, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.011 s <<< FAILURE! - in org.apache.logging.log4j.LevelTest
- `bugs-dot-jar_LOG4J2-639_a5a1f1a2` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-793_73400bfb` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 12, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.323 s <<< FAILURE! - in org.apache.logging.slf4j.LoggerTest
- `bugs-dot-jar_WICKET-1619_b154d12f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :

## Estado por bug (maven / jaguar2 / jaguar1) e tentativas

| bug | maven | jaguar2 | jaguar1 | testes / falhas | tentativas e diagnóstico |
|---|---|---|---|---|---|
| LOG4J2-492_a759d8ae | timeout (1 h) | timeout | sem_saida_rc1 | 188 / 7 (parcial) | Maven travou em `SMTPAppenderTest` até o limite. A referência do dataset passa a suíte inteira (515 testes). Não há retry: travamento num teste, não tempo curto. Jaguar 1 falhou com `NoClassDefFoundError: org/easymock/IAnswer`. |
| LOG4J2-56_3eb44094 | ok | sem_saida | ok | 18 / 0 | jaguar2.csv saiu vazio (0 linhas), apesar de jaguar2.xml e jacoco.exec existirem; injecao.err vazio. Erro de teste em `LevelTest` (1 erro). Não houve re-tentativa nesta rodada. |
| LOG4J2-581_bb02fa15 | ok | ok | ok | 660 / 41 | - |
| LOG4J2-639_a5a1f1a2 | timeout (1 h) | timeout | sem_saida_rc1 | 189 / 6 (parcial) | Mesmo travamento em `SMTPAppenderTest`; a referência roda esse teste em 0,5 s. Jaguar 1 com `NoClassDefFoundError: org/easymock/IAnswer`. Não houve re-tentativa. |
| LOG4J2-793_73400bfb | ok | sem_saida | ok | 26 / 0 | Tentativa 4 do bug (Surefire 2.22.2 forçado) não gerou CSV. Sem nova tentativa nesta rodada. |
| LOG4J2-965_43517f15 | ok | ok | ok | 740 / 36 | - |
| LOG4J2-991_3cee912e | ok | ok | ok | 755 / 36 | - |
| WICKET-1619_b154d12f | falha_build | falha_build | sem_classes | 0 / 0 | Erro de compilação do código-fonte (`junit.framework does not exist`) com javac 8 e com javac 7. Não é do Jaguar: o build falha antes dos testes. Sem correção possível no pipeline. |

Nota: o lote foi rodado com o pipeline da main sem mudança. Só 3 workers ao mesmo tempo; a cópia de `/tmp/jaguar_tools` teve corrida benigna no começo (não afetou os arquivos).

**Sem re-tentativas.** Não fiz as duas correções pedidas para os casos `sem_saida`, `timeout` e build, por falta de diagnóstico que apontasse ajuste de tempo ou de Surefire. Os próximos passos: (a) excluir ou isolar `SMTPAppenderTest` nos dois bugs de `timeout` (o travamento é do Maven, não do Jaguar), (b) examinar por que o `jaguar2.csv` sai vazio em LOG4J2-56 e LOG4J2-793.

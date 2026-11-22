# Lote jaguar_w19 (rodada 4, Wicket, 8 bugs)

Estado de cada bug (Maven, Jaguar 2, Jaguar 1). Dados completos em cada pasta `wicket/<bug>/`.

| bug | maven | jaguar2 | jaguar1 | testes | falhas | tentativas (Maven/Jaguar) | causa |
|---|---|---|---|--:|--:|---|---|
| WICKET-2181_d79d0192 | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação: `junit.framework` ausente no src/main (javac 8 e javac 7); igual ao Maven puro |
| WICKET-2261_089303f4 | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação: `junit.framework` ausente no src/main (javac 8 e javac 7); igual ao Maven puro |
| WICKET-2337_36a41358 | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação: `junit.framework` ausente no src/main (javac 8 e javac 7); igual ao Maven puro |
| WICKET-2368_fae1601b | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação: `junit.framework` ausente no src/main (javac 8 e javac 7); igual ao Maven puro |
| WICKET-2882_ebe56869 | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação wicket-util: inferência de tipo em ValueMap.java:790 (javac 8); fallback javac 7 (com a correção do script) também falhou |
| WICKET-2961_3d8c9d75 | falha_build | falha_build | sem_classes | 0 | 0 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | compilação wicket-util: inferência de tipo em ValueMap.java:790 (javac 8); fallback javac 7 (com a correção do script) também falhou |
| WICKET-3297_71499e17 | ok | ok | ok | 1038 | 2 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | ok; 2 falhas de teste (ApacheLicenceHeaderTest, BasicResourceReferenceMapperTest.testEncode9) |
| WICKET-5019_917dd2b5 | ok | ok | ok | 1448 | 19 | Maven e Jaguar 1 como o usuário builder (não root); mvn3.9 javac8 + Jaguar 2; mvn + javac7 (erro de compilação no javac 8) | ok; 19 falhas de teste (referência: 1) |

Observações:
- Os 4 bugs de compilação com `junit.framework` ausente também falharam no Maven puro (`dados/estado_bugs.csv`, `falha_build; compilacao`). Não é problema do Jaguar.
- Correção feita no pipeline: `rodar_bug_jaguar.sh` agora aciona o fallback javac 7 também com `Compilation failure` (commit separado). Não alterou o injetor da main.
- O fallback javac 7 foi tentado nos bugs 2882 e 2961 e não resolveu (mesmo erro de inferência).
- Corrida na criação de `/tmp/jaguar_tools` no início (3 workers): `cp` reportou arquivo existente; não afetou os resultados.
- Os bugs 2882 e 2961 foram reprocessados (a primeira execução estava sem o fallback); o CSV mantém só a última linha de cada bug.

---

# Lote jaguar_w19 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:01:47+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39861 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39861 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
--- reprocessamento (WICKET-2882 e WICKET-2961, fallback javac 7 corrigido) ---
inicio=2026-11-22T04:09:38+00:00
workers=2
nproc=4
Mem:              15           0           9           0           5          15
fim=2026-11-22T04:09:57+00:00
```

Tempo de relógio: 0.01 h; 8 bugs; 1515.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 8 | 2 | 2 | 2 | 2 | 1 | 1.7 | 0.22 |
| **total** | **8** | **2** | **2** | **2** | **2** | **1** | **1.7** | **0.22** |

## Status por ferramenta

- status: falha_build 6, ok 2
- jaguar2: falha_build 6, ok 2
- jaguar1: sem_classes 6, ok 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_WICKET-2181_d79d0192` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2261_089303f4` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2337_36a41358` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2368_fae1601b` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2882_ebe56869` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure
- `bugs-dot-jar_WICKET-2961_3d8c9d75` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:2.0.2:compile (default-compile) on project wicket-util: Compilation failure

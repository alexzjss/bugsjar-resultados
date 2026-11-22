# Frente jaguar_w14 (rodada 4) - resumo final

Lote: `lotes/rodada4/jaguar_w14.txt` (cópia em `lotes/jaguar_w14.txt`), 8 bugs do logging-log4j2, Jaguar 2 + Jaguar 1 (Maven puro não rodado nesta frente: o `status` do Maven vem do `rodar_bug_jaguar.sh`).
Branch: `jaguar-w14`. Resultados: `resultados/nuvem/jaguar_w14/` (rodada principal, 3 workers) e `resultados/nuvem/jaguar_w14_retry1/` (repetição sequencial, 1 worker, timeouts de 5400 s).

## Estado de cada bug

| bug | maven | jaguar2 | jaguar1 | testes / falhas (rodada principal) | repetição (retry1) |
|---|---|---|---|---|---|
| LOG4J2-143_1461f1f6 | ok | ok | ok | 158 / 29 | não precisou |
| LOG4J2-258_7b38965d | ok | ok | ok | 329 / 38 | não precisou |
| LOG4J2-147_17296089 | ok | ok | timeout | 161 / 32 | timeout (Maven, 43 testes, trava em `SocketReconnectTest`) |
| LOG4J2-259_09175c8b | timeout | timeout | sem_saida_rc1 | 138 / 6 | timeout (Maven, 141 testes) |
| LOG4J2-260_9d817953 | timeout | timeout | sem_saida_rc1 | 141 / 4 | timeout (Maven, 141 testes) |
| LOG4J2-293_25cb587a | timeout | timeout | sem_saida_rc1 | 208 / 16 | timeout (Maven, 178 testes) |
| LOG4J2-293_ca59ece6 | timeout | timeout | sem_saida_rc1 | 404 / 43 | timeout (Maven, 178 testes) |
| LOG4J2-310_3f1e0fdc | timeout | timeout | sem_saida_rc1 | 175 / 6 | timeout (Maven, 178 testes) |

Contagem: 2 bugs com jaguar2 e jaguar1 `ok` (143, 258); 1 com jaguar2 `ok` e jaguar1 `timeout` (147); 5 com timeout no Maven/Jaguar 2 e `sem_saida_rc1` no Jaguar 1 (259, 260, 293 x2, 310). Nenhum bug foi resolvido pela repetição.

## Tentativas

- **Tentativa 0** (rodada principal, 3 workers, timeout 3600 s): executou os 8 bugs. Causa observada: concorrência entre workers. Os testes SMTP/socket usam portas fixas (`ServerSocket.bind` falhou no 259), e o Jaguar 1 travou em "Initializing server" no 147.
- **Tentativa 1** (`jaguar_w14_retry1`, 1 worker, timeout 5400 s): repetiu os 6 que falharam, em sequência. Resultado: os 6 deram timeout de novo, em 43 a 178 testes. No 147, o Maven trava em `SocketReconnectTest` (mesmo ponto nas duas execuções), então o problema não é só concorrência; é um teste que trava neste ambiente.
- **Tentativa 2**: não feita. Os ajustes disponíveis (mais workers, timeout maior, fila sequencial) já foram usados na tentativa 1. Nova tentativa exigiria alterar testes ou excluí-los, o que muda o conjunto de testes do bug; não fiz isso sem aval.

## Observações

- Os timeouts de Maven (3600 s e 5400 s) são o limite real: 293 `ca59ece6` chegou a 404 testes na primeira rodada, então a suíte é lenta, não necessariamente travada. O 147 é o caso que trava de verdade (43 testes nas duas tentativas).
- O injetor da main não foi alterado. Arquivos de lote em `lotes/jaguar_w14.txt` e `lotes/jaguar_w14_retry1.txt` são cópias/listas auxiliares.
- Tempo de relógio: rodada principal 04:02 a 07:06 UTC; retry 07:07 a 16:07 UTC.

---

## Resumo automático (gerado por `resumo_lote_jaguar.py`)

# Lote jaguar_w14 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:02:41+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41817 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41817 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T07:06:36+00:00
```

Tempo de relógio: 3.07 h; 8 bugs; 2.6 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| logging-log4j2 | 8 | 3 | 3 | 2 | 2 | 1 | 54.1 | 7.21 |
| **total** | **8** | **3** | **3** | **2** | **2** | **1** | **54.1** | **7.21** |

## Status por ferramenta

- status: timeout 5, ok 3
- jaguar2: timeout 5, ok 3
- jaguar1: sem_saida_rc1 5, ok 2, timeout 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_LOG4J2-147_17296089` maven=ok jaguar2=ok jaguar1=timeout: [ERROR] There are test failures.
- `bugs-dot-jar_LOG4J2-259_09175c8b` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-260_9d817953` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-293_25cb587a` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-293_ca59ece6` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer
- `bugs-dot-jar_LOG4J2-310_3f1e0fdc` maven=timeout jaguar2=timeout jaguar1=sem_saida_rc1: Exception in thread "main" java.lang.NoClassDefFoundError: org/easymock/IAnswer

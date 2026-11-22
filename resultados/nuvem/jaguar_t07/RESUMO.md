# Lote jaguar_t07 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T12:40:57+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41391 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41391 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T13:29:22+00:00
```

Tempo de relógio: 0.81 h; 1 bugs; 1.2 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| logging-log4j2 | 1 | 1 | 0 | 1 | 0 | 0 | 15.3 | 0.26 |
| **total** | **1** | **1** | **0** | **1** | **0** | **0** | **15.3** | **0.26** |

## Status por ferramenta

- status: ok 1
- jaguar2: sem_saida 1
- jaguar1: ok 1

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_LOG4J2-1402_7792679c` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.055 s <<< FAILURE! - in org.apache.logging.log4j.core.util.ShutdownCallbackRegistryTest

## Bugs sem resultado nesta frente (interrompidos)

Os 5 bugs da lista eram para reexecução com 2 h. Só o LOG4J2-1402 concluiu. Os outros 4 não têm `result.json`:

- `bugs-dot-jar_ACCUMULO-189_cd7feb4d`: Maven terminou às 12:56 UTC. O Jaguar 1 parou em 12:57 (exceção no log, ver `interrompidos/accumulo_*/jaguar1_1.log.gz`) e o processo do bug (órfão desde que o runner parou às 13:29) deixou de existir sem gravar o resultado; a causa do fim não foi confirmada. Não reexecutado: não cabia no prazo (~1 h).
- `bugs-dot-jar_LOG4J2-385_7c2ce5cf`, `bugs-dot-jar_LOG4J2-139_50e19247`, `bugs-dot-jar_LOG4J2-310_3f1e0fdc`: o Surefire travou em `SMTPAppenderTest` (porta 8199 ocupada dentro da mesma JVM, sob o modo de JVM única desta rodada). Nas tentativas, o teste ficou esperando até ser encerrado manualmente. Causa do travamento: a porta SMTP de teste não é liberada entre testes na JVM única. Não reexecutado: a rodada precisaria de Surefire com mais de uma JVM, o que muda o protocolo.

Ver `interrompidos/` (logs parciais comprimidos). Logs de 385/139/310 foram removidos antes de serem copiados; só os `tentativas.txt` e o status ficam registrados aqui.

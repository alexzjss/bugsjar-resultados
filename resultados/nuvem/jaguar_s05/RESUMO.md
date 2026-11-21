# Lote jaguar_s05 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T06:16:12+00:00
workers=3
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43193 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43193 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
```

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 1 | 1 | 1 | 1 | 1 | 1 | 5.9 | 0.10 |
| **total** | **1** | **1** | **1** | **1** | **1** | **1** | **5.9** | **0.10** |

## Status por ferramenta

- status: ok 1
- jaguar2: ok 1
- jaguar1: ok 1

## Bugs em que algum Jaguar não deu ok


## Bugs sem resultado (5 de 6)

Os cinco pararam no meio sem mensagem de erro. Cada um teve duas tentativas (limite da frente) e não foram rodados de novo. As reservas `.claim` ficaram nas pastas de propósito. Logs parciais comprimidos e explicação em `falhas/LEIA.txt`.

| bug | projeto | o que parou | tentativas |
|---|---|---|---|
| bugs-dot-jar_CAMEL-7213_336663c9 | camel-core | Maven, no meio dos testes (tentativa 1 parou cedo, sem maven.log) | 2 |
| bugs-dot-jar_CAMEL-7478_69b00a31 | camel-core | Maven, no meio dos testes | 2 |
| bugs-dot-jar_OAK-1894_35562cce | oak-core | Jaguar 1, logo depois do BUILD SUCCESS do Maven | 2 |
| bugs-dot-jar_OAK-1178_f2bb1a17 | oak-core | Jaguar 1, logo depois do BUILD SUCCESS do Maven | 2 |
| bugs-dot-jar_WICKET-5071_6e794ad0 | wicket-core | Jaguar 1, logo depois do BUILD SUCCESS do Maven (javac7) | 2 |

Causa: não identificada. Os processos somem sem erro, 3 a 6 minutos depois de iniciar. Em duas tentativas de OAK-1178 e WICKET-5071 o Maven terminou e o Jaguar 1 começou, mas o processo parou no meio. Não há mensagem de kernel para confirmar um kill externo (OOM).

Observação: o cabeçalho de `ambiente.txt` (`inicio=06:16`) é da última reinicialização, não do início da frente (01:21 de Brasília).

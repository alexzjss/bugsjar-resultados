# Lote jaguar_w11 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-22T04:02:15+00:00
workers=3
nproc=4
Mem:              15           0           9           0           5          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44643 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=44643 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-22T05:08:22+00:00
```

Tempo de relógio: 1.10 h; 8 bugs; 7.3 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| jackrabbit-oak | 8 | 8 | 8 | 8 | 8 | 3 | 12.8 | 1.71 |
| **total** | **8** | **8** | **8** | **8** | **8** | **3** | **12.8** | **1.71** |

## Status por ferramenta

- status: ok 8
- jaguar2: ok 8
- jaguar1: ok 8

## Bugs em que algum Jaguar não deu ok



## Estado por bug (maven, jaguar2, jaguar1)

| bug | módulo | maven | jaguar2 | jaguar1 | testes | falhas | erros | observação |
|---|---|---|---|---|--:|--:|--:|---|
| OAK-2388_487de751 | oak-lucene | ok | ok | ok | 374 | 1 | 0 |  |
| OAK-2439_beaca1a4 | oak-lucene | ok | ok | ok | 379 | 1 | 0 |  |
| OAK-2649_72d24f4b | oak-lucene | ok | ok | ok | 418 | 1 | 0 |  |
| OAK-2465_60186813 | oak-core | ok | ok | ok | 1890 | 3 | 0 |  |
| OAK-3020_147515ae | oak-lucene | ok | ok | ok | 459 | 1 | 1 |  |
| OAK-3013_eabb4066 | oak-core | ok | ok | ok | 2184 | 1 | 0 |  |
| OAK-3110_d10362c0 | oak-lucene | ok | ok | ok | 466 | 1 | 0 |  |
| OAK-2864_f51ea2a2 | oak-core | ok | ok | ok | 2233 | 0 | 4 | 1ª tentativa: timeout 1h (OutOfMemoryError em SegmentDataStoreBlobGCTest com -Xmx512m do próprio projeto); reexecução com timeout 2h: ok |

Testes, falhas e erros são do Maven (`resultados.csv`). Tentativas arquivadas em `resultados/nuvem/jaguar_w11/_tentativas/`.

Nota: o cabeçalho (`fim=`, tempo de relógio) é do lote original; a reexecução do OAK-2864 levou mais ~26 min depois disso.

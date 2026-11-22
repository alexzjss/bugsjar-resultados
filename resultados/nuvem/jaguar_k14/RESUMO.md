# Lote jaguar_k14 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:01:25+00:00
workers=1
nproc=4
Mem:              15           0          15           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43493 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=43493 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
```

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| commons-math | 1 | 1 | 1 | 1 | 1 | 1 | 5.1 | 0.08 |
| jackrabbit-oak | 2 | 2 | 2 | 2 | 2 | 1 | 1.5 | 0.05 |
| maven | 1 | 1 | 1 | 1 | 1 | 0 | 1.1 | 0.02 |
| wicket | 3 | 3 | 3 | 3 | 3 | 2 | 0.8 | 0.04 |
| **total** | **7** | **7** | **7** | **7** | **7** | **4** | **1.7** | **0.19** |

## Status por ferramenta

- status: ok 7
- jaguar2: ok 7
- jaguar1: ok 7

## Bugs em que algum Jaguar não deu ok


## Falha definitiva (acrescentada à mão, fora do gerador)

- **ACCUMULO-334** (`accumulo`, `src/core`): sem `result.json`. Maven OK; Jaguar 2 com saída gravada; **Jaguar 1 sem XML**.
  Três execuções pararam no mesmo ponto (depois do teste #61, `IntersectingIteratorTest.test4`) com
  NullPointerException no monitor de classloader do Accumulo, e o processo/worker morreram sem gravar resultado.
  Detalhes e arquivos completos em `accumulo/bugs-dot-jar_ACCUMULO-334_9d8cc45d/FALHA_DEFINITIVA.md`.

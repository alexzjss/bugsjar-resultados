# Lote corr6_n - resumo (fork do Jaguar 2, matriz de cobertura)

```
inicio=2026-12-05T16:03:44+00:00
workers=1
nproc=4
Mem:              15           0          12           0           2          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32877 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=32877 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-12-05T16:08:03+00:00
```

Tempo de relógio: 0.07 h; 2 bugs; 27.8 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | matriz ok | matriz consistente | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| wicket | 2 | 2 | 2 | 2 | 2 | 2 | 2.1 | 0.07 |
| **total** | **2** | **2** | **2** | **2** | **2** | **2** | **2.1** | **0.07** |

## Status por ferramenta

- status: ok 2
- jaguar2: ok 2
- matriz: ok 2

## Bugs sem matriz ou com Jaguar 2 não ok


## Resultado por bug (corr6_n, fork / matriz de cobertura)

| bug | Maven | Jaguar 2 | fork (matriz) | Jaguar 1 | observações |
|---|---|---|---|---|---|
| WICKET-2882_ebe56869 | ok | ok (3156 linhas) | **válida** (886 testes x 23568 colunas, consistente) | válido (validar_formatos: sim, jaguar_c98) | falha de referência reproduzida |
| WICKET-2961_3d8c9d75 | ok | ok (1646 linhas) | **válida** (890 testes x 23863 colunas, consistente) | válido (validar_formatos: sim, jaguar_c98) | falha de referência reproduzida |

- Causa anterior (`sem_matriz`/`falha_build`): compiler-plugin 2.0.2 (sem versão no pom) ignora o javac 7 e o checkout não tem `pom.xml` na raiz. As correções já estavam em `ferramentas/nuvem/ajustes_bug.sh` (blocos corr5_e); nenhuma edição de script foi necessária nesta rodada.
- Alteração feita pelo script: `pom.xml` raiz fixa `maven-compiler-plugin` 3.1 (ver `alteracoes.txt` de cada bug). Código de teste e de produção intactos.
- Tentativas: 0 (Maven como builder) -> 1 (mvn 3.9 + javac 8 + Jaguar 2, erro de compilação) -> 3 (mvn + javac 7), ok.
- `python3 ferramentas/consolidacao/validar_formatos.py`: os dois bugs aparecem válidos em Maven, Jaguar 2, Jaguar 1 e fork (a validação aponta para a pasta `j2fork_c98`; a saída de `corr6_n` tem matriz consistente igualmente).

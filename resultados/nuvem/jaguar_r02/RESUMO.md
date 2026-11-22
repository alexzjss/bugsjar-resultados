# Lote jaguar_r02 - resumo (Jaguar 2 + Jaguar 1)

```
inicio=2026-11-21T00:59:44+00:00
workers=3
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41177 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=41177 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-21T01:00:23+00:00
```

Tempo de relógio: 0.01 h; 7 bugs; 646.2 bugs/hora

| projeto | bugs | maven ok | jaguar2 ok | jaguar1 ok | os dois ok | ref reproduzida | média min | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 7 | 1 | 0 | 2 | 0 | 0 | 0.8 | 0.09 |
| **total** | **7** | **1** | **0** | **2** | **0** | **0** | **0.8** | **0.09** |

## Status por ferramenta

- status: falha_build 6, ok 1
- jaguar2: falha_build 5, sem_saida 2
- jaguar1: sem_classes 5, ok 2

## Bugs em que algum Jaguar não deu ok

- `bugs-dot-jar_ACCUMULO-1518_df4b1985` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <goals> should be placed before <phase>
- `bugs-dot-jar_ACCUMULO-2713_6138a80f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <goals> should be placed before <phase>
- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` maven=ok jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-2962_2fd7633f` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <goals> should be placed before <phase>
- `bugs-dot-jar_ACCUMULO-3006_d6472040` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <goals> should be placed before <phase>
- `bugs-dot-jar_ACCUMULO-3077_17654199` maven=falha_build jaguar2=sem_saida jaguar1=ok: [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-3385_a3267d3e` maven=falha_build jaguar2=falha_build jaguar1=sem_classes: [ERROR] The xml element <goals> should be placed before <phase>

## Conferência final (nota manual)

- Lista: 7 bugs, 7 `result.json`. O RESUMO acima é da 2ª passada (só os 5 refeitos, ~1 min de relógio); o tempo
  total de máquina foi de ~8 min (1ª passada, 7 bugs, 3 workers, 00:27–00:34 UTC) mais ~1 min (2ª passada).
- Contagem final por status (7 bugs): status_maven falha_build 6, ok 1; jaguar2 falha_build 5, sem_saida 2;
  jaguar1 sem_classes 5, ok 2. Nenhum bug com os dois Jaguar ok.
- Causas (e correções desta frente, na branch jaguar-r02):
  - 2962, 3385, 3006, 2713, 1518: 1ª tentativa, "<configuration> should be placed before <executions>" (plugin
    surefire). Corrigido no injetor (b7a83a9e: configuração antes de executions). 2ª tentativa, com a correção: o
    erro deixou de aparecer e apareceu "<goals> should be placed before <phase>" (dentro de <execution> do surefire).
    Não corrigido: o limite de 2 tentativas por bug foi atingido. Próximo passo: ordenar o plugin como o sortpom
    espera (ou rodar `sortpom:sort` antes do verify).
  - 3077: falha_build no módulo `test`, que não resolve `org.apache.accumulo:accumulo-native:tar.gz:1.7.0-SNAPSHOT`.
    O módulo `test` depende do artefato nativo, que não entra no `-pl ... -am`. No Maven puro do lote
    (resultados/maven_lotes) o reator foi de 7 módulos e o `test` nunca compilou. Não é do injetor; não refeito
    (a lista de módulos é do bug). Os testes de server/base e server/tserver rodaram; jaguar1 ok.
  - 2899: maven ok (226 testes, 1 falha), jaguar2 sem_saida (conhecido), jaguar1 ok.

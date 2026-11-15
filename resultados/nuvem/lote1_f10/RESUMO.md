# Lote lote1_f10 - resumo

```
inicio=2026-11-15T11:51:40+00:00
workers=4
nproc=4
Mem:              15           0          14           0           0          15
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37251 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=37251 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T13:03:42+00:00
```

Tempo de relógio: 1.20 h; 57 bugs; 47.5 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 2 | 2 | 0 | 0 | 0 | 0 | 1 | 165 | 0.09 |
| camel | 5 | 4 | 0 | 1 | 0 | 0 | 1 | 1372 | 1.91 |
| flink | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 786 | 0.44 |
| jackrabbit-oak | 20 | 11 | 8 | 1 | 0 | 0 | 4 | 286 | 1.59 |
| maven | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 26 | 0.01 |
| wicket | 27 | 2 | 25 | 0 | 0 | 0 | 1 | 24 | 0.18 |

## Bugs que não deram ok

- `bugs-dot-jar_CAMEL-9672_84922699` (timeout): 
- `bugs-dot-jar_FLINK-3260_6968a57a` (timeout): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-1789_08ba79d4` (falha_build): [ERROR] Failed to execute goal on project oak-core: Could not collect dependencies for project org.apache.jackrabbit:oak-core:bundle:1.1-SNAPSHOT
- `bugs-dot-jar_OAK-1933_2e16a983` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-remote-resources-plugin:1.4:process (default) on project oak-core: Failed to resolve dependencies for one or more projects in the reactor.
- `bugs-dot-jar_OAK-208_daf9a4ef` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-225_e33328e0` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-3310_4416a9f8` (timeout): 
- `bugs-dot-jar_OAK-4397_e33516d5` (falha_build): [ERROR] Failed to execute goal on project oak-jcr: Could not collect dependencies for project org.apache.jackrabbit:oak-jcr:bundle:1.6-SNAPSHOT
- `bugs-dot-jar_OAK-509_b896c926` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-621_00b4b8a0` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_OAK-93_0be7e8f0` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_WICKET-2065_9da430fb` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-2350_cd281092` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-294_5c592d85` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_WICKET-3272_c86b972a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3454_f1e854b3` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3617_7ae109a6` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3721_1858bc18` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-3872_3feb0e3a` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4014_e60bac5f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4109_8f7805f8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4255_c250db9c` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4309_b4274415` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4398_f88721fd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4519_e62ded51` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4616_dd1df04b` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4753_21a47387` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-4839_8b294488` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5056_56169634` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5094_74e77676` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5203_2293764f` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5259_a9e56e1e` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_WICKET-5426_fb45a781` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5500_825da305` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.3.2:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5572_cd414fa5` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.
- `bugs-dot-jar_WICKET-5701_087c0a26` (falha_build): [ERROR] Failed to execute goal net.alchim31.maven:yuicompressor-maven-plugin:1.4.0:compress (default) on project wicket-core: Execution default of goal net.alchim31.maven:yuicompressor-maven-plugin:1.

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_CAMEL-7456_02da984a`: ausentes ['org.apache.camel.component.vm.VmMultipleConsumersMultipleContextTest.testVmMultipleConsumersMultipleContext'], extras ['org.apache.camel.UnitOfWorkSyncProcessTest.testUnitOfWorkSync', 'org.apache.camel.component.properties.PropertiesComponentLoadPropertiesFromFileTest.testPropertiesComponentParameterizedPropertyPrefix', 'org.apache.camel.component.properties.PropertiesComponentTest.testPropertiesComponentParameterizedPropertyPrefix', 'org.apache.camel.language.XPathRouteConcurrentBigTest.testConcurrent', 'org.apache.camel.language.tokenizer.XMLTokenizeLanguageTest.testSendMoreParentsMessageToTokenize']

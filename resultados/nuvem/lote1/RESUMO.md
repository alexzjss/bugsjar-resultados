# Lote lote1 - resumo

```
inicio=2026-11-15T11:46:03+00:00
workers=3
nproc=4
Mem:              15          10           3           0           2           4
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39351 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
Picked up JAVA_TOOL_OPTIONS: -Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=39351 -Dhttp.nonProxyHosts=localhost|127.0.0.1|::1|127.*|0.*|::|169.254.*|api.anthropic.com|api-staging.anthropic.com|api-pr-preview.anthropic.com|mcp-proxy.anthropic.com|mcp-proxy-staging.anthropic.com|registry.npmjs.org|jsr.io|npm.jsr.io|pypi.org|files.pythonhosted.org|index.crates.io|proxy.golang.org|host.docker.internal|10.*|172.16.*|172.17.*|172.18.*|172.19.*|172.20.*|172.21.*|172.22.*|172.23.*|172.24.*|172.25.*|172.26.*|172.27.*|172.28.*|172.29.*|172.30.*|172.31.*|192.168.*|100.64.0.0/10|*.svc.cluster.local|*.svc.cluster.local -Djdk.http.auth.tunneling.disabledSchemes= -Djdk.http.auth.proxying.disabledSchemes=
fim=2026-11-15T11:49:30+00:00
```

Tempo de relógio: 0.06 h; 334 bugs; 5808.7 bugs/hora

| projeto | bugs | ok | falha_build | timeout | sem_testes | outros | ref reproduzida | média s | horas somadas |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| accumulo | 61 | 40 | 21 | 0 | 0 | 0 | 22 | 92 | 1.56 |
| camel | 39 | 14 | 25 | 0 | 0 | 0 | 4 | 508 | 5.51 |
| commons-math | 88 | 86 | 2 | 0 | 0 | 0 | 64 | 91 | 2.22 |
| flink | 45 | 21 | 5 | 19 | 0 | 0 | 9 | 736 | 9.20 |
| logging-log4j2 | 62 | 61 | 1 | 0 | 0 | 0 | 10 | 210 | 3.62 |
| maven | 39 | 33 | 6 | 0 | 0 | 0 | 20 | 35 | 0.38 |

## Bugs que não deram ok

- `bugs-dot-jar_ACCUMULO-2659_019edb16` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2671_17344890` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2713_6138a80f` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2742_1f7dd2d5` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2899_31aea2ad` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2952_11d11e0d` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-2974_5eceb10e` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3006_d6472040` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3143_ddd2c3bc` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3218_1b35d263` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3242_15e83709` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3383_97f16db4` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3385_a3267d3e` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3408_81d25bc2` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-3424_27d4ee21` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-366_db4a291f` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-4029_5ca779a0` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-4098_a2c2d38a` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-4113_27300d81` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check-licenses) on project accumulo-project: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-ja
- `bugs-dot-jar_ACCUMULO-412_5594b2e0` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_ACCUMULO-412_be2fdba7` (falha_build): [ERROR] There are test failures.
- `bugs-dot-jar_CAMEL-3276_205420e2` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_CAMEL-3281_f7dd2fff` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_CAMEL-3314_4badd9c5` (falha_build): [ERROR] [ERROR] Some problems were encountered while processing the POMs:
- `bugs-dot-jar_CAMEL-3388_0919a0f6` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3394_18e1a142` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3395_8433e6db` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3428_320545cd` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3433_e76d23b0` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3448_b345dd82` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3498_b4606700` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3531_41e4b5b9` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3535_b56d2962` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3545_050c542e` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3617_02626724` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3690_2a3f3392` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3709_4c37e773` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3727_ff2713d1` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3757_c1b2f2f8` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3760_5225e6e3` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3789_9319e139` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3791_52106681` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3847_de9399f3` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-3878_b9094cb5` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-4011_cbffff59` (falha_build): [ERROR] COMPILATION ERROR :
- `bugs-dot-jar_CAMEL-7016_4ed448c7` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.16:test (default-test) on project camel-core: Execution default-test of goal org.apache.maven.plugins:maven-surefire-plu
- `bugs-dot-jar_MATH-988_d270055e` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.14.1:test (default-test) on project commons-math3: Execution default-test of goal org.apache.maven.plugins:maven-surefir
- `bugs-dot-jar_MATH-996_86545dab` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.15:test (default-test) on project commons-math3: Execution default-test of goal org.apache.maven.plugins:maven-surefire-
- `bugs-dot-jar_FLINK-1167_259f10c0` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-remote-resources-plugin:1.5:process (default) on project flink-runtime: Failed to resolve dependencies for one or more projects in the rea
- `bugs-dot-jar_FLINK-1686_1f726e48` (falha_build): 
- `bugs-dot-jar_FLINK-1922_ccd574a4` (falha_build): [ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:2.17:test (default-test) on project flink-runtime: ExecutionException: java.lang.RuntimeException: The forked VM terminate
- `bugs-dot-jar_FLINK-1930_4dbf030a` (timeout): 
- `bugs-dot-jar_FLINK-1951_adb321d6` (falha_build): 
- `bugs-dot-jar_FLINK-1985_495a5c3c` (falha_build): 
- `bugs-dot-jar_FLINK-2082_0cfa43d7` (timeout): 
- `bugs-dot-jar_FLINK-2109_d594d024` (timeout): [ERROR] There are test failures.
- `bugs-dot-jar_FLINK-2294_fef9f115` (timeout): 
- `bugs-dot-jar_FLINK-2412_a56aad74` (timeout): 
- `bugs-dot-jar_FLINK-2460_a17d4e82` (timeout): 
- `bugs-dot-jar_FLINK-2484_d738430c` (timeout): 
- `bugs-dot-jar_FLINK-2515_06e2da35` (timeout): 
- `bugs-dot-jar_FLINK-2658_ce68cbd9` (timeout): [ERROR] [11/15/2026 07:29:45.402] [TestingActorSystem-akka.actor.default-dispatcher-4] [akka://TestingActorSystem/user/$a] Kill (akka.actor.ActorKilledException)
- `bugs-dot-jar_FLINK-2707_3e233a38` (timeout): 
- `bugs-dot-jar_FLINK-2713_63d9800e` (timeout): 
- `bugs-dot-jar_FLINK-2734_8b40bb7a` (timeout): 
- `bugs-dot-jar_FLINK-2754_68912126` (timeout): 
- `bugs-dot-jar_FLINK-2763_af477563` (timeout): 
- `bugs-dot-jar_FLINK-2802_88a97768` (timeout): 
- `bugs-dot-jar_FLINK-2812_e494c279` (timeout): 
- `bugs-dot-jar_FLINK-2817_5dfc897b` (timeout): 
- `bugs-dot-jar_FLINK-2964_76bebd42` (timeout): 
- `bugs-dot-jar_FLINK-2968_59685903` (timeout): 
- `bugs-dot-jar_LOG4J2-234_2d7d6311` (falha_build): [ERROR] Failed to execute goal on project log4j-core: Could not resolve dependencies for project org.apache.logging.log4j:log4j-core:jar:2.0-beta6-SNAPSHOT
- `bugs-dot-jar_MNG-4565_c6529932` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-4565_c6529932/
- `bugs-dot-jar_MNG-5613_bef7fac6` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-5613_bef7fac6/
- `bugs-dot-jar_MNG-5645_af1ecd5f` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-5645_af1ecd5f/
- `bugs-dot-jar_MNG-5647_cdb8ad6d` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-5647_cdb8ad6d/
- `bugs-dot-jar_MNG-5655_96337372` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-5655_96337372/
- `bugs-dot-jar_MNG-5687_3d2d8619` (falha_build): [ERROR] Failed to execute goal org.apache.rat:apache-rat-plugin:0.10:check (check) on project maven: Too many files with unapproved license: 4 See RAT report in: /tmp/w/bugs-dot-jar_MNG-5687_3d2d8619/

## Bugs ok com falhas diferentes da referência

- `bugs-dot-jar_CAMEL-6948_f744afd9`: ausentes ['org.apache.camel.component.vm.VmMultipleConsumersMultipleContextTest.testVmMultipleConsumersMultipleContext'], extras ['org.apache.camel.UnitOfWorkSyncProcessTest.testUnitOfWorkSync', 'org.apache.camel.impl.DefaultProducerCacheTest.testReleaseProducerInvokesStopAndShutdownByNonSingeltonProducers', 'org.apache.camel.language.XPathRouteConcurrentBigTest.testConcurrent', 'org.apache.camel.processor.SplitterWithScannerIoExceptionTest.testSplitterStreamingWithError', 'org.apache.camel.processor.aggregator.AggregateProcessorTest.testAggregateForceCompletion']
- `bugs-dot-jar_LOG4J2-385_7c2ce5cf`: ausentes ['org.apache.logging.log4j.core.appender.rolling.PatternProcessorTest.testGetNextTimeHourlyReturnsFirstMinuteOfNextHour', 'org.apache.logging.log4j.core.appender.rolling.PatternProcessorTest.testGetNextTimeMinutelyReturnsFirstSecondOfNextMinute', 'org.apache.logging.log4j.core.appender.rolling.PatternProcessorTest.testGetNextTimeSecondlyReturnsFirstMillisecOfNextSecond'], extras ['org.apache.logging.log4j.core.appender.SocketAppenderTest.testTCPAppender', 'org.apache.logging.log4j.core.appender.SyslogAppenderTest.testTCPStructuredAppender', 'org.apache.logging.log4j.core.appender.SyslogAppenderTest.testUDPStructuredAppender', 'org.apache.logging.log4j.core.appender.TLSSyslogAppenderTest.sendLargeLegacyBSDMessageOverTLS', 'org.apache.logging.log4j.core.appender.TLSSyslogAppenderTest.sendLegacyBSDMessagesOverTLS']

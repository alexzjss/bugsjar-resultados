Piloto: rodar Maven nestes 6 bugs do Bugs.jar e comparar tempo com a linha de base local. Para cada bug, clone o repositório do projeto em https://github.com/bugs-dot-jar/<projeto> e faça checkout da branch com o nome do bug. Use JDK 8 (instale se necessário, mais Maven). Rode `mvn test` no modo indicado (reator com `-pl <módulo> -am` e `-DfailIfNoTests=false -Dmaven.test.failure.ignore=true`; ou na raiz) e registre: build ok?, testes, falhas, erros, segundos de relógio.

Bugs (projeto / branch / módulo / segundos locais / testes locais / falhas locais):
1. jackrabbit-oak / bugs-dot-jar_OAK-888_6d82cb64 / oak-commons / 8s / 7 / 1
2. maven / bugs-dot-jar_MNG-4695_bb39b480 / maven-model-builder / 25s / 83 / 2
3. logging-log4j2 / bugs-dot-jar_LOG4J2-127_029e79da / api / 29s / 47 / 2
4. jackrabbit-oak / bugs-dot-jar_OAK-379_621a5101 / oak-core / 43s / 266 / 1
5. flink / bugs-dot-jar_FLINK-2567_948b6e05 / flink-core / 55s / 956 / 6
6. commons-math / bugs-dot-jar_MATH-723_1352a70f / raiz / 82s / 3197 / 2

Dica: o dataset traz `.bugs-dot-jar/test-results.txt` com os testes que falham na referência; confira se as falhas batem. Meça também nproc, RAM e a versão do JDK/Maven do ambiente. Se algum bug falhar por dependência ou compilação, registre a causa e siga adiante, sem gastar muito tempo. Entregue no final uma tabela (bug, ok?, testes, falhas, segundos na nuvem vs local) e um parágrafo dizendo se a nuvem foi mais rápida e o que atrapalhou. Não altere os repositórios nem faça push.

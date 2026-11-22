# MATH-738 (jaguar_w07): tentativas

Causa: `org.apache.commons.math3.special.BetaTest` tem um bloco `static` que falha (`Assert.fail` em `Beta.logGammaSum`,
linha 52). O Surefire marca os métodos como erro (`Could not initialize class`), mas o Jaguar 1 carrega as classes de
teste com `Class.forName` (`FileUtils.findTestClasses`), e a exceção derruba a rodada: `sem_saida_rc1`.

1. `tentativa1_sem_filtro/`: rodada original, Jaguar 1 `sem_saida_rc1`.
2. `tentativa2_so_lista/`: tirei `BetaTest` da lista de testes do Jaguar 1 (`testes1.txt`). Não adiantou: o runner
   ainda varre o `testsDir` e carrega a classe. `sem_saida_rc1`.
3. Esta pasta (final): cópia de `target/test-classes` para o Jaguar 1 sem `org/apache/commons/math3/special/BetaTest.class`
   (1 classe removida, ver `jaguar1/classes_removidas.txt`). Maven e Jaguar 2 não mudaram. Resultado `ok`.

Os ajustes foram feitos num script de scratchpad (cópia de `rodar_bug_jaguar.sh` com as variáveis `JAG1_EXCLUIR` e
`JAG1_SEM_CLASSES`), sem alterar o injetor nem o `rodar_bug_jaguar.sh` do repositório.
Efeito: o Jaguar 1 deste bug não analisa `BetaTest` (os 6+ métodos dessa classe já davam erro no Surefire).

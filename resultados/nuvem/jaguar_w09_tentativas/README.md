# Tentativas de correção (jaguar_w09)

Script: cópia de `ferramentas/nuvem/rodar_bug_jaguar.sh` com o passo 4 (repetição com Surefire 2.22.2) desativado
(`if false`), REPO e WORK fixos. Injetor da main não foi alterado.

## FLINK-2713 (tentativa 1)
- Resultado: Maven `falha_build` (rc=1) com o Surefire do projeto (2.18.1) e o listener injetado.
- Jaguar 2: `sem_saida`. Jaguar 1: `sem_saida_rc1` (NoClassDefFoundError org/mockito/stubbing/Answer, porque o
  Maven quebrou e não há classpath de teste completo).
- Conclusão: o Surefire forçado a 2.22.2 é necessário para o build passar; com ele o listener do Jaguar 2 ainda não
  grava `jaguar2.csv` (causa não identificada nos logs; 241 bugs de rodadas anteriores têm o mesmo `sem_saida`).

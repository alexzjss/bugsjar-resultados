# jaguar_b04: diagnóstico e correções

Primeiro erro de compilação (WICKET-2202, maven.log da 1ª tentativa, com o injetor de origin/main):
`[ERROR] COMPILATION ERROR` com 22 erros `package junit.framework does not exist` em DiffUtil.java, AbstractLicenseHeaderHandler.java etc.
Causa: injetor. O junit 3.8.1 vem herdado do pai com escopo provided; o injetor criava a dependência junit 4.12 no módulo
com escopo test e o código principal deixava de compilar. Correção na branch: commit dab048f0e (escopo efetivo).
Os erros de inferência do javac 8 (ValueMap.java:785, ClassStreamHandler.java:548) são do código do projeto e já são tratados pelo fallback para javac 7.

Segundo problema (WICKET-5686, 2ª tentativa): `falha_build`, Surefire 2.22.2 forçado com provedor surefire-junit47:2.17 herdado do pai
(NoSuchMethodError). Correção: commit 88ad16bf0 (versão do provedor forçada junto com o plugin).

WICKET-5686 final (maven ok, jaguar2 sem_saida, jaguar1 ok) — causa do sem_saida, não corrigida (2 tentativas usadas):
`java.io.IOException: Error while analyzing .../ApplicationContextMock.class` ← `IllegalArgumentException` em `ClassVisitor.<init>` do ASM.
O classpath de teste tem asm 4.2 (transitivo de cglib 3.1 e easymock 3.2) mais perto que o asm 9.1 do Jaguar 2, então o ASM
antigo recebe o api do asm 9.1. É conflito de dependência do projeto, exposto pela injeção. Um possível conserto (não aplicado,
mudaria o classpath de teste): declarar org.ow2.asm:asm:9.1 no módulo, o que precisaria de checagem do efeito nos testes de cglib/easymock.
Jaguar 1 deu ok (a classe de teste carrega sem o listener).

Notas: a 1ª rodada teve um erro de cópia de /tmp/jaguar_tools/settings_nuvem.xml (dois workers copiando ao mesmo tempo);
os arquivos ficaram idênticos ao repositório, sem efeito nos resultados.

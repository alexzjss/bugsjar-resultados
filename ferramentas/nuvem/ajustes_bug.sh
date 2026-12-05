# Ajustes por projeto que não mudam o código do bug (só o que o build precisa para achar dependências). Uso: source ajustes_bug.sh
# (depois do clone, dentro de "$WT"); preenche AJ_FLAGS (flags extras do mvn) e registra em "$OUT/alteracoes.txt".
AJ_FLAGS=()
# jackrabbit-oak: o pom do oak-parent define <jackrabbit.version>X-SNAPSHOT</jackrabbit.version>; esse SNAPSHOT não existe mais em nenhum
# repositório ("Could not find artifact org.apache.jackrabbit:jackrabbit-api:jar:2.6-SNAPSHOT"; 48 bugs falhavam no Maven por isso).
# Usa a versão publicada correspondente (2.6-SNAPSHOT -> 2.6.0, 2.13.0-SNAPSHOT -> 2.13.0). Piloto: OAK-135 compila com 2.6.0.
_jr=$(grep -rhoE '<jackrabbit\.version>[0-9.]+-SNAPSHOT</jackrabbit\.version>' --include=pom.xml . 2>/dev/null | head -1 | sed -E 's#<[^>]*>##g; s#-SNAPSHOT##')
if [ -n "$_jr" ]; then
  case "$_jr" in [0-9]*.[0-9]*.[0-9]*) ;; *) _jr="$_jr.0";; esac
  AJ_FLAGS+=("-Djackrabbit.version=$_jr")
  echo "jackrabbit.version: SNAPSHOT inexistente -> $_jr publicada (-Djackrabbit.version=$_jr no mvn; código do bug intacto)" >> "$OUT/alteracoes.txt"
fi
unset _jr

# camel 2.6 (investigação do Camel no Maven, lotes investigar_camel_maven_a/b). Dois problemas de POM, mesmo bug (CAMEL-3395 é o piloto):
# (1) O camel-core declara spring-context (opcional) com <exclusion> de spring-beans e spring-core. Sem spring-beans no classpath de
#     compilação, o javac 8 falha com "cannot access InitializingBean" (DefaultManagementAgent, JmxMBeanAssembler). O spring-beans já
#     vai para o classpath de teste pelo spring-aop, então tirar só essa exclusão não muda os testes. Trocar a versão do Spring por
#     -Dspring-version não resolve (o erro continua): a exclusão é o que importa.
# (2) Os componentes declaram o pai org.apache.camel:camel-parent:2.6-SNAPSHOT sem <relativePath> (o padrão ../pom.xml aponta para o
#     pom errado) e esse pai não existe em nenhum repositório. O Maven recusa o reactor inteiro ("Non-resolvable parent POM"), mesmo com
#     -pl camel-core -am. Ponho <relativePath> apontando para parent/pom.xml (só nos poms que não têm). Instalar o pai com "mvn -N install"
#     resolveria, mas o repositório local do Maven muda entre usuários (builder) e a instalação ficaria fora do ajustes.
if [ -f parent/pom.xml ] && grep -q "<artifactId>camel-parent</artifactId>" parent/pom.xml 2>/dev/null; then
  python3 - "$OUT/alteracoes.txt" <<'PYEOF'
import os, re, sys
log = sys.argv[1]
linhas = []
spring_re = re.compile(r'<dependency>\s*<groupId>org\.springframework</groupId>\s*<artifactId>spring-context</artifactId>.*?</dependency>', re.S)
excl_beans = re.compile(r'\s*<exclusion>\s*<groupId>org\.springframework</groupId>\s*<artifactId>spring-beans</artifactId>\s*</exclusion>')
parent_re = re.compile(r'(<parent>\s*<groupId>org\.apache\.camel</groupId>\s*<artifactId>camel-parent</artifactId>\s*<version>2\.6-SNAPSHOT</version>)(\s*</parent>)')
parent_pom = os.path.abspath('parent/pom.xml')
n_spring = n_rel = 0
for raiz, dirs, arqs in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('target', '.git')]
    for a in arqs:
        if a != 'pom.xml':
            continue
        p = os.path.join(raiz, a)
        s = open(p, encoding='utf-8', errors='surrogateescape').read()
        s2 = spring_re.sub(lambda m: excl_beans.sub('', m.group(0)), s)
        if s2 != s:
            n_spring += 1
        if os.path.abspath(p) != parent_pom and not re.search(r'<relativePath>', s2):
            rel = os.path.relpath(parent_pom, os.path.dirname(os.path.abspath(p)))
            s3 = parent_re.sub(lambda m: m.group(1) + '\n    <relativePath>' + rel + '</relativePath>' + m.group(2), s2, count=1)
            if s3 != s2:
                n_rel += 1
                s2 = s3
        if s2 != s:
            open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s2)
with open(log, 'a') as f:
    if n_spring:
        f.write(f"camel: exclusão do spring-beans no spring-context removida em {n_spring} pom(s) (InitializingBean no classpath de compilação; código intacto)\n")
    if n_rel:
        f.write(f"camel: <relativePath> para parent/pom.xml em {n_rel} pom(s) de componente (camel-parent:2.6-SNAPSHOT não existe no repositório; código intacto)\n")
PYEOF
fi
# camel-core 2.6-2.8 (investigar_camel_maven_b, 12 bugs; piloto CAMEL-3545): o camel-core declara o spring-context como
# opcional, excluindo spring-beans e spring-core, e traz o spring-aop só em escopo de teste, que é quem puxa o spring-beans.
# Resultado: spring-beans não entra no classpath de COMPILAÇÃO e o javac falha com "cannot access InitializingBean"
# (JmxMBeanAssembler/DefaultManagementAgent). Não é versão: -Dspring-version=3.1.4.RELEASE falha igual (testado).
# Correção: declara o spring-beans (versão ${spring-version} do parent, escopo compile) no camel-core/pom.xml, logo antes
# do spring-context. Só mexe no pom quando o padrão aparece (spring-aop presente e spring-beans sem declaração direta).
if [ -f camel-core/pom.xml ] && grep -q '<artifactId>spring-aop</artifactId>' camel-core/pom.xml; then
  _sb=$(python3 - camel-core/pom.xml <<'PY'
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
sem_excl = re.sub(r'<exclusion>.*?</exclusion>', '', s, flags=re.S)
if '<artifactId>spring-beans</artifactId>' in sem_excl or '<artifactId>spring-context</artifactId>' not in s:
    print('nao'); sys.exit(0)
dep = ('    <dependency>\n      <groupId>org.springframework</groupId>\n      <artifactId>spring-beans</artifactId>\n'
       '      <version>${spring-version}</version>\n      <scope>compile</scope>\n    </dependency>\n')
i = s.index('<artifactId>spring-context</artifactId>')
j = s.rfind('<dependency>', 0, i)
open(p, 'w', encoding='utf-8').write(s[:j] + dep + s[j:])
print('sim')
PY
)
  if [ "$_sb" = sim ]; then
    AJ_FLAGS+=("-Dcamel.ajuste.spring-beans=1")   # marca no log do Maven que o ajuste foi aplicado
    echo "spring-beans: camel-core/pom.xml ganhou spring-beans \${spring-version} em escopo compile (javac não via o spring-beans, só escopo de teste)" >> "$OUT/alteracoes.txt"
  fi
  unset _sb
fi

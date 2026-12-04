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

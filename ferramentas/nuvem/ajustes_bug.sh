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

# jackrabbit-oak, versão FIXA no pom (investigação corr3-oakjcr; lote investigar_oakjcr, piloto OAK-4166): o oak-jcr/pom.xml declara
# jackrabbit-jcr-tests com <version>2.13.0-SNAPSHOT</version> literal (comentário OAK-3858), não pela propriedade ${jackrabbit.version}
# (essa vale 2.12.1 no oak-parent). Por isso o -Djackrabbit.version acima não pega, e o reactor falha em oak-jcr com
# "Could not resolve dependencies ... jackrabbit-jcr-tests:jar:2.13.0-SNAPSHOT" (o SNAPSHOT não existe mais). Reescreve só a versão
# SNAPSHOT literal dos artefatos org.apache.jackrabbit:jackrabbit-* para a release publicada (X-SNAPSHOT -> X; 2.13.0 está no Central).
# Só afeta <version> literal terminada em -SNAPSHOT dentro de dependência org.apache.jackrabbit; o código do bug não é tocado.
if grep -rqE '<version>[0-9.]+-SNAPSHOT</version>' --include=pom.xml oak-jcr 2>/dev/null; then
  python3 - "$OUT/alteracoes.txt" <<'PYEOF'
import os, re, sys
log = sys.argv[1]
dep_re = re.compile(r'<dependency>\s*<groupId>org\.apache\.jackrabbit</groupId>\s*<artifactId>(jackrabbit-[\w.-]+)</artifactId>.*?</dependency>', re.S)
ver_re = re.compile(r'(<version>)(\d+(?:\.\d+)*)-SNAPSHOT(</version>)')
msgs = []
for raiz, dirs, arqs in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('target', '.git')]
    if 'pom.xml' not in arqs:
        continue
    p = os.path.join(raiz, 'pom.xml')
    s = open(p, encoding='utf-8', errors='surrogateescape').read()
    def fix(m):
        def v(mv):
            msgs.append(f"{p}: {m.group(1)} {mv.group(2)}-SNAPSHOT -> {mv.group(2)}")
            return mv.group(1) + mv.group(2) + mv.group(3)
        return ver_re.sub(v, m.group(0))
    s2 = dep_re.sub(fix, s)
    if s2 != s:
        open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s2)
with open(log, 'a') as f:
    for m in msgs:
        f.write("jackrabbit versão fixa: " + m + " (SNAPSHOT inexistente -> release publicada; código intacto)\n")
PYEOF
fi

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

# corr5_a, jackrabbit-oak OAK-1186: o checkout "bugado" traz oak-core/.../mongomk/ResetDiff.java, mas o developer-patch.diff CRIA esse arquivo
# ("new file mode"): é sobra do estado corrigido. Ele chama NodeDocument.removeDeleted (também só do patch), então o oak-core não compila do zero
# ("cannot find symbol NodeDocument.removeDeleted"). A referência só compilou "2 source files" incrementalmente sobre classes velhas.
# Remove o arquivo que o patch cria, voltando ao estado bugado real (nada o referencia no código bugado). Não toca código de teste.
_rd=oak-core/src/main/java/org/apache/jackrabbit/oak/plugins/mongomk/ResetDiff.java
if [ -f "$_rd" ] && [ -f .bugs-dot-jar/developer-patch.diff ] && ! grep -rq "removeDeleted" oak-core/src/main/java/org/apache/jackrabbit/oak/plugins/mongomk/NodeDocument.java \
   && grep -A1 "^diff --git a/$_rd" .bugs-dot-jar/developer-patch.diff | grep -q "new file mode"; then
  rm -f "$_rd"
  echo "OAK-1186: ResetDiff.java removido (arquivo criado pelo developer-patch mas presente no checkout bugado; usa NodeDocument.removeDeleted inexistente e quebra a compilação; código de teste intacto)" >> "$OUT/alteracoes.txt"
fi
unset _rd

# wicket 1.3.0-incubating (WICKET-294, -428, -442; corr5_b): o root pom lista testing/wicket-threadtest, cujo pai é wicket-jdk15
# com <relativePath>../../pom.xml</relativePath> (aponta para o wicket-parent, não para o jdk-1.5/pom.xml). O Maven então
# recusa o reactor inteiro ("Non-resolvable parent POM ... wicket-jdk15:pom:1.3.0-incubating-SNAPSHOT (absent)"), mesmo com -pl.
# Corrige só o relativePath para ../../jdk-1.5/pom.xml; o código do bug não é tocado.
if [ -f testing/wicket-threadtest/pom.xml ] && [ -f jdk-1.5/pom.xml ] && grep -q '<artifactId>wicket-jdk15</artifactId>' testing/wicket-threadtest/pom.xml; then
  sed -i 's#<relativePath>\.\./\.\./pom\.xml</relativePath>#<relativePath>../../jdk-1.5/pom.xml</relativePath>#' testing/wicket-threadtest/pom.xml
  echo "wicket: testing/wicket-threadtest/pom.xml relativePath ../../pom.xml -> ../../jdk-1.5/pom.xml (pai wicket-jdk15 não resolvia; código intacto)" >> "$OUT/alteracoes.txt"
fi

# wicket, arquivos "novos" do patch do desenvolvedor que ficaram no checkout do bug (corr5_b; WICKET-2334 e WICKET-5701).
# Nesses dois bugs a árvore do bug já traz uma classe que só existe por causa do patch de correção e não compila contra o código com defeito:
#  - WICKET-2334 (tratado com ecj tolerante, abaixo): wicket-devutils/.../DebugBarInitializer.java chama DebugBar.registerContributor(contrib, Application), método que só o patch cria;
#  - WICKET-5701: websocket-core/.../WebSocketMessageBroadcastHandler.java usa AbstractWebSocketProcessor.NO_PAGE_ID, que só o patch torna não-privado.
# Nenhuma outra classe referencia esses arquivos (só o wicket.properties do devutils, em tempo de execução). A referência do dataset
# rodou os testes do módulo mesmo assim; aqui o arquivo é excluído da COMPILAÇÃO (<excludes> do maven-compiler-plugin no pom do módulo).
# O arquivo e o código de teste permanecem intactos.
_excl_fonte() {  # _excl_fonte <pom do módulo> <padrão a excluir>
  python3 - "$1" "$2" <<'PYEOF'
import re, sys
p, pat = sys.argv[1], sys.argv[2]
s = open(p, encoding='utf-8', errors='surrogateescape').read()
plug = ('<plugin><groupId>org.apache.maven.plugins</groupId><artifactId>maven-compiler-plugin</artifactId>'
        '<configuration><excludes><exclude>%s</exclude></excludes></configuration></plugin>' % pat)
sem_pm = re.sub(r'<pluginManagement>.*?</pluginManagement>', '', s, flags=re.S)
if '<build>' in sem_pm and re.search(r'<build>.*?<plugins>', sem_pm, re.S):
    # já há <plugins> fora do pluginManagement: insere depois do último </pluginManagement> (ou do <build>)
    i = s.find('</pluginManagement>')
    if i >= 0:
        j = s.find('<plugins>', i); j = j + len('<plugins>')
    else:
        j = s.find('<plugins>') + len('<plugins>')
    s = s[:j] + plug + s[j:]
elif '<build>' in s:
    i = s.find('</pluginManagement>')
    j = (i + len('</pluginManagement>')) if i >= 0 else s.find('<build>') + len('<build>')
    s = s[:j] + '<plugins>' + plug + '</plugins>' + s[j:]
else:
    j = s.rfind('</project>')
    s = s[:j] + '<build><plugins>' + plug + '</plugins></build>\n' + s[j:]
open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s)
PYEOF
  echo "wicket: $1 exclui $2 da compilação (classe só do patch, não compila contra o código com defeito; arquivo e testes intactos)" >> "$OUT/alteracoes.txt"
}
case "${B:-}" in
  bugs-dot-jar_WICKET-2334_*)
    # Em vez de excluir o DebugBarInitializer (os testes falhos então não cobrem código nenhum e o CSV do Jaguar 2 sai vazio), compila o
    # wicket-devutils com o compilador do Eclipse em modo tolerante (proceedOnError + failOnError=false): o método com erro vira
    # "Unresolved compilation problem" em tempo de execução, o DebugBarInitializer.class existe e os 2 testes de StatelessCheckerTest erram
    # em tempo de execução como na referência do dataset (Errors: 2). Só o pom do módulo muda; fonte e testes intactos.
    python3 - wicket-devutils/pom.xml <<'PYEOF'
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', errors='surrogateescape').read()
plug = ('<plugin><groupId>org.apache.maven.plugins</groupId><artifactId>maven-compiler-plugin</artifactId><version>3.8.1</version>'
        '<configuration><compilerId>eclipse</compilerId><failOnError>false</failOnError><source>1.5</source><target>1.5</target>'
        '<compilerArguments><proceedOnError/></compilerArguments></configuration><dependencies>'
        '<dependency><groupId>org.codehaus.plexus</groupId><artifactId>plexus-compiler-eclipse</artifactId><version>2.8.8</version></dependency>'
        '<dependency><groupId>org.eclipse.jdt</groupId><artifactId>ecj</artifactId><version>3.16.0</version></dependency></dependencies></plugin>')
j = s.rfind('</project>')
open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s[:j] + '<build><plugins>' + plug + '</plugins></build>\n' + s[j:])
PYEOF
    echo "wicket: wicket-devutils/pom.xml compila com ecj 3.16 (proceedOnError, failOnError=false): DebugBarInitializer só compila com o método que o patch cria; fonte e testes intactos" >> "$OUT/alteracoes.txt";;
  bugs-dot-jar_WICKET-5701_*) _excl_fonte wicket-native-websocket/wicket-native-websocket-core/pom.xml '**/ws/api/WebSocketMessageBroadcastHandler.java';;
esac

# wicket 1.5 (WICKET-2993, -3065; corr5_b): o pom raiz declara o maven-compiler-plugin sem <version>, então o Maven usa o 2.0.2 do super-pom.
# O 2.0.2 não aceita fork/executable (a fallback do javac 7 do rodar_bug.sh é ignorada) e o javac 8 rejeita a inferência de genéricos em
# wicket-util ValueMap.java:790 ("inference variable T has incompatible upper bounds"). Fixa a versão 3.1 do plugin; o código fica intacto.
case "${B:-}" in
  bugs-dot-jar_WICKET-2993_*|bugs-dot-jar_WICKET-3065_*)
    python3 - pom.xml <<'PYEOF'
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8', errors='surrogateescape').read()
s2 = re.sub(r'(<artifactId>maven-compiler-plugin</artifactId>)(\s*)(<configuration>)', r'\1\2<version>3.1</version>\2\3', s, count=1)
if s2 != s:
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s2)
PYEOF
    echo "wicket: pom.xml fixa maven-compiler-plugin 3.1 (sem versão = 2.0.2, que ignora o fork do javac 7; código intacto)" >> "$OUT/alteracoes.txt";;
esac

# wicket 1.2/1.3 sem pom na raiz (WICKET-16, -208; corr5_b): só há wicket-parent/ e wicket/ lado a lado, cada um com seu pom (pai por relativePath).
# Cria um pom agregador na raiz (só módulos wicket-parent e o módulo-alvo) para que "-pl <mod> -am" funcione como nos demais bugs.
# O agregador é arquivo novo de build; nenhum código do bug nem de teste é tocado.
if [ ! -f pom.xml ] && [ "${MODS:-.}" != "." ] && [ -f "${MODS%%,*}/pom.xml" ]; then
  {
    echo '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>'
    echo '<groupId>agregador.corr5</groupId><artifactId>agregador</artifactId><version>1</version><packaging>pom</packaging><modules>'
    [ -f wicket-parent/pom.xml ] && echo '<module>wicket-parent</module>'
    echo "<module>${MODS%%,*}</module></modules></project>"
  } > pom.xml
  echo "sem pom na raiz: criado pom.xml agregador (módulos wicket-parent e ${MODS%%,*}); código intacto" >> "$OUT/alteracoes.txt"
fi

# logging-log4j2 LOG4J2-147/378/470 (corr5_e): o SocketReconnectTest muda a configuração do log4j (-Dlog4j.configurationFile no @BeforeClass),
# mas com UMA JVM para todas as classes (exigência do Jaguar 2/1) o LogManager já foi inicializado por testes anteriores: o appender
# de socket nunca conecta, o servidor do teste fica em accept() e futureIn.get() espera para sempre (jstack: SocketReconnectTest:70).
# Isso travava o Jaguar 2 e o Jaguar 1 (timeout) nesses 3 bugs. Exclui só essa classe do Surefire (código de teste intacto; no Maven
# puro, com uma JVM por classe, ela roda normalmente). Só vale para as rodadas Jaguar/fork (a variável é lida por injetar_jaguar2.py).
case "${B:-${BUG:-}}" in
  *LOG4J2-147_*|*LOG4J2-378_*|*LOG4J2-470_*)
    export JAGUAR_EXCLUI="**/SocketReconnectTest.java,**/SocketMessageLossTest.java"
    echo "SocketReconnectTest e SocketMessageLossTest excluídas do Surefire na rodada Jaguar/fork (trava com uma JVM só); código de teste intacto" >> "$OUT/alteracoes.txt";;
esac

# logging-log4j2 LOG4J2-410 (corr6_d): CSV do Jaguar 2 vazio por DUAS causas.
# (1) o log4j-slf4j-impl tem duas execuções do Surefire (default-test e test-optional, esta só com OptionalTest). Cada execução é uma JVM e o
# listener do Jaguar 2 grava target/jaguar2.csv no fim da JVM: a 2ª (OptionalTest, passa) sobrescrevia o CSV da 1ª (o que tem o teste que falha).
# Exclui OptionalTest na rodada Jaguar/fork (variável lida por injetar_jaguar2.py); o Maven puro continua rodando as duas execuções.
# (2) o teste que falha, SerializeTest.testLogger (NotSerializableException em oos.writeObject(logger)), cria o logger num INICIALIZADOR DE CAMPO
# (`Logger logger = LoggerFactory.getLogger(...)`). No JUnit 4 a instância do teste é criada ANTES de testStarted (BlockJUnit4ClassRunner.runChild:
# runLeaf(methodBlock(method), ...)), então o listener do Jaguar 2 zera a cobertura depois do único código do módulo que o teste executaria, e o
# teste cobre 0 linhas. ALTERA CÓDIGO DE TESTE (só na cópia de trabalho): move as duas atribuições de campo para dentro do testLogger(), sem mudar
# o que o teste verifica nem o resultado (mesma exceção, mesma linha de falha lógica). Vale para Maven/Jaguar/fork deste bug.
case "${B:-${BUG:-}}" in
  *LOG4J2-410_*)
    export JAGUAR_EXCLUI="**/OptionalTest.java"
    echo "OptionalTest excluída do Surefire na rodada Jaguar/fork (a execução test-optional sobrescrevia o jaguar2.csv da default-test); código de teste intacto nesta parte" >> "$OUT/alteracoes.txt"
    _st=log4j-slf4j-impl/src/test/java/org/apache/logging/slf4j/SerializeTest.java
    if [ -f "$_st" ] && grep -q 'Logger logger = LoggerFactory.getLogger("LoggerTest");' "$_st"; then
      python3 - "$_st" <<'PYEOF'
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
s = s.replace('    Logger logger = LoggerFactory.getLogger("LoggerTest");\n', '    Logger logger;\n', 1)
s = s.replace('    XLogger xlogger = XLoggerFactory.getXLogger("LoggerTest");\n', '    XLogger xlogger;\n', 1)
s = s.replace('    public void testLogger() throws Exception {\n', '    public void testLogger() throws Exception {\n        logger = LoggerFactory.getLogger("LoggerTest");\n        xlogger = XLoggerFactory.getXLogger("LoggerTest");\n', 1)
open(p, 'w', encoding='utf-8').write(s)
PYEOF
      echo "CÓDIGO DE TESTE ALTERADO (cópia de trabalho): $_st: inicializadores de campo logger/xlogger movidos para o início de testLogger() (o JUnit 4 cria a instância antes de testStarted, e o Jaguar 2 não via cobertura nenhuma)" >> "$OUT/alteracoes.txt"
    fi
    unset _st;;
esac

# wicket 1.3.x (WICKET-128, 16, 172, 2882, 2961 ... corr5_e): o repositório não tem pom.xml na raiz (só wicket/, wicket-parent/, ...), então
# "mvn -pl wicket" falha com "Could not find the selected project in the reactor: wicket @". Cria na cópia de trabalho um pom agregador
# mínimo na raiz listando o módulo pedido; não toca código nem poms do bug.
if [ ! -f pom.xml ] && [ "${MODS:-.}" != "." ] && [ -f "$MODS/pom.xml" ]; then
  _mods=""; for _m in ${MODS//,/ }; do _mods="$_mods<module>$_m</module>"; done
  printf '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>aj.agregador</groupId><artifactId>agregador</artifactId><version>1</version><packaging>pom</packaging><modules>%s</modules></project>\n' "$_mods" > pom.xml
  echo "pom.xml agregador criado na raiz (repositório sem pom raiz; módulos: ${MODS})" >> "$OUT/alteracoes.txt"
  unset _mods _m
fi

# wicket 1.3/1.4 (WICKET-2882, WICKET-2961; corr5_e): compiler-plugin 2.0.2 (sem versão no pom) ignora -Dmaven.compiler.executable, então o
# fallback com javac 7 (tentativa 3) nunca valia e o javac 8 falha em ValueMap.java:790 ("inference variable T#1 has incompatible upper
# bounds", inferência de genéricos mais estrita no javac 8). Fixa a versão 3.1 do compiler-plugin (suporta fork/executable) no pom raiz;
# o código do bug e o resto do pom ficam intactos. Com a versão 3.1 o fallback javac 7 compila (testado em WICKET-2882, wicket-util).
case "${B:-}" in
  *WICKET-2882_*|*WICKET-2961_*)
    if [ -f pom.xml ] && grep -q '<artifactId>maven-compiler-plugin</artifactId>' pom.xml; then
      python3 - <<'PYEOF'
import re
s = open('pom.xml', encoding='utf-8', errors='surrogateescape').read()
s2 = re.sub(r'(<artifactId>maven-compiler-plugin</artifactId>)(?!\s*<version>)', r'\1<version>3.1</version>', s)
open('pom.xml', 'w', encoding='utf-8', errors='surrogateescape').write(s2)
PYEOF
      echo "pom.xml raiz: maven-compiler-plugin fixado em 3.1 (2.0.2 ignora o executable do javac 7); código intacto" >> "$OUT/alteracoes.txt"
    fi;;
esac

# wicket 1.3 (WICKET-16, corr5_e): a classe de teste NønÅsciiPäge tem nome de arquivo com caracteres não ASCII; com locale POSIX
# (sun.jnu.encoding ANSI_X3.4-1968) o javac não acha o arquivo e dá "cannot find symbol class NønÅsciiPäge" no testCompile.
# Usa locale UTF-8 e sun.jnu.encoding=UTF-8 nesse bug (só ambiente; código intacto).
case "${B:-}" in
  *WICKET-16_*)
    export LC_ALL=C.UTF-8 LANG=C.UTF-8
    export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dsun.jnu.encoding=UTF-8 -Dfile.encoding=UTF-8"
    echo "locale C.UTF-8 + sun.jnu.encoding=UTF-8 (nome de arquivo de teste não ASCII); código intacto" >> "$OUT/alteracoes.txt";;
esac

# wicket-bean-validation (WICKET-5102, corr5_e): o teste usa @Rule static (válido no JUnit 4.10 do projeto, rejeitado pelo 4.11 embutido no
# jar do Jaguar 1). rodar_bug_jaguar.sh põe o junit do projeto à frente no classpath do Jaguar 1 quando J1_JUNIT_PROJETO está definida.
case "${B:-}" in *WICKET-5102_*) export J1_JUNIT_PROJETO=1;; esac

# accumulo 1.7.0-SNAPSHOT (corr5_c, ACCUMULO-3077): o módulo `test` declara accumulo-native:tar.gz como dependência de compilação. Esse tar.gz só
# nasce na fase package (assembly do módulo server/native) e o SNAPSHOT não está em nenhum repositório; com `mvn test` o Maven falha em
# "Could not resolve dependencies for project accumulo-test" (a referência do dataset também falhava aí) e os testes de accumulo-test nunca rodam.
# Os testes unitários não usam a biblioteca nativa (só o assembly de integração a empacota): tira só essa <dependency> do test/pom.xml.
if [ -f test/pom.xml ] && grep -q '<artifactId>accumulo-native</artifactId>' test/pom.xml && grep -A1 '<artifactId>accumulo-native</artifactId>' test/pom.xml | grep -q 'tar.gz'; then
  python3 - test/pom.xml "$OUT/alteracoes.txt" <<'PYEOF'
import re, sys
p, log = sys.argv[1:3]
s = open(p, encoding='utf-8', errors='surrogateescape').read()
s2, n = re.subn(r'[ \t]*<dependency>\s*<groupId>org\.apache\.accumulo</groupId>\s*<artifactId>accumulo-native</artifactId>\s*<type>tar\.gz</type>\s*</dependency>[ \t]*\n?', '', s)
if n:
    open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s2)
    open(log, 'a').write(f"accumulo test/pom.xml: dependência accumulo-native:tar.gz removida ({n}x; o tar.gz só existe na fase package e o SNAPSHOT não existe nos repositórios); código do bug e dos testes intactos\n")
PYEOF
fi

# ACCUMULO-1544 (corr6_a, Jaguar 2): o teste que falha (MiniAccumuloClusterTest) falha no @BeforeClass (MiniAccumuloCluster.start sobe o Initialize,
# que é onde está o patch: "--username root"). Falha de classe não passa por testStarted/testFinished, o JaguarJUnitRunListener original não
# salva cobertura e o jaguar2.csv sai vazio. O injetar_jaguar2.py usa um listener que estende o original (ferramentas/jaguar2/classfail) e
# registra a falha de classe como teste que falhou. Só o bug em questão; não toca em código de teste nem de produção.
case "${B:-}" in
  *ACCUMULO-1544_*)
    export JAGUAR2_CLASSFAIL_JAR="$REPO/ferramentas/jaguar2/classfail/jaguar2-classfail-listener.jar"
    echo "Jaguar 2: listener ClassFailJaguarListener (falha de @BeforeClass vira teste que falhou, com a cobertura dela); código do bug e dos testes intactos" >> "$OUT/alteracoes.txt";;
esac

# accumulo ACCUMULO-3077 (corr6_b): o módulo test depende de accumulo-native:tar.gz:1.7.0-SNAPSHOT, artefato que só existe no reactor depois da
# fase package (não há SNAPSHOT publicado); com a fase "test" o reactor falha em accumulo-test ("Could not resolve dependencies"), nem o
# Maven nem o Jaguar 2 rodam o teste que falha (StatusCombinerMacTest). Usa a fase package (lida por rodar_bug_jaguar/j2fork via MVN_FASE);
# código de teste e do bug intactos.
case "${B:-}" in
  bugs-dot-jar_ACCUMULO-3077_*)
    export MVN_FASE=package
    # o teste que falha (StatusCombinerMacTest) roda no módulo "test", mas o patch está em server/base (Initialize, ReplicationTableUtil):
    # sem isso o agente do módulo test só olha test/target/classes e o jaguar2.csv sai vazio. O Jaguar 2 aceita vários diretórios (separador ":").
    export J2_EXTRA_MOD=test J2_CLASSES_EXTRA="server/base/target/classes:server/tserver/target/classes"
    echo "ACCUMULO-3077: mvn package no lugar de test (accumulo-native:tar.gz só existe no reactor após package); código intacto" >> "$OUT/alteracoes.txt";;

# logging-log4j2 LOG4J2-104 (corr6_c): os 21 testes falham no CONSTRUTOR da classe de teste (campo `TestLogger logger = (TestLogger)
# LogManager.getLogger(..)` -> ClassCastException, o provider de teste não é achado antes do patch). O JUnit 4 roda o construtor ANTES de
# fireTestStarted, e o listener do Jaguar 2 zera a cobertura no testStarted: as linhas do LogManager ficam fora de todo teste que falha e o
# CSV sai vazio (csv_vazio). Usa um listener que só zera depois de gravar o teste (ferramentas/jaguar2/extra_log4j2_104). Código de teste e
# do bug intactos. Só vale para Jaguar 2 (Jaguar 1 e Maven não usam o listener).
esac

case "${B:-${BUG:-}}" in
  *LOG4J2-104_*)
    mkdir -p /tmp/jaguar_tools && cp "$REPO/ferramentas/jaguar2/extra_log4j2_104/jaguar2-semreset.jar" /tmp/jaguar_tools/ && chmod a+rX /tmp/jaguar_tools /tmp/jaguar_tools/jaguar2-semreset.jar
    export JAGUAR_LISTENER="saeg.JaguarSemResetListener" JAGUAR_LISTENER_CP="/tmp/jaguar_tools/jaguar2-semreset.jar"
    echo "Jaguar 2: listener saeg.JaguarSemResetListener (não zera cobertura no testStarted; falha ocorre no construtor do teste); código de teste intacto" >> "$OUT/alteracoes.txt";;

# logging-log4j2 LOG4J2-56 (corr6_e): o teste que falha (LevelTest.testDefault) sai por exceção e não cobre linha na suíte completa
# (JaCoCo não marca probe em saída por exceção; Level já inicializado) -> jaguar2.csv vazio. Ver passo 10 de rodar_bug_jaguar.sh.
esac

case "${B:-${BUG:-}}" in
  *LOG4J2-56_*) export J2_SO_FALHANDO=1;;

# logging-log4j2 LOG4J2-793 (corr6_f): o teste que falha (LoggerTest.supportsCustomSLF4JMarkers) lança ClassCastException em
# Log4jLogger.getMarker (o cast que o patch corrige). O JaCoCo só marca o probe de um bloco quando ele termina normalmente, então uma exceção
# implícita (checkcast) que atravessa o método deixa TODAS as linhas sem cobertura: o jaguar2.csv saía vazio. Dentro de um try/catch o JaCoCo
# marca o probe das linhas do bloco. Na cópia de trabalho a linha do getMarker é envolvida, NA MESMA LINHA (numeração preservada), por
# try { ... } catch (RuntimeException e) { throw e; }: semântica idêntica. Só código de produção da cópia de trabalho; o código de teste não é tocado.
esac

case "${B:-}" in
  *LOG4J2-793_*)
    python3 - <<'PYEOF'
f = 'log4j-slf4j-impl/src/main/java/org/apache/logging/slf4j/Log4jLogger.java'
s = open(f, encoding='utf-8').read()
old = "        return marker != null ? ((org.apache.logging.slf4j.Log4jMarker) marker).getLog4jMarker() : null;\n"
new = "        try { return marker != null ? ((org.apache.logging.slf4j.Log4jMarker) marker).getLog4jMarker() : null; } catch (final RuntimeException e) { throw e; }\n"
if old in s:
    open(f, 'w', encoding='utf-8').write(s.replace(old, new))
PYEOF
    echo "Log4jLogger.getMarker (código de produção, só na cópia de trabalho): return ... envolvido em try { } catch (RuntimeException e) { throw e; } na mesma linha, para o JaCoCo registrar a cobertura de um método que termina em ClassCastException; semântica igual; código de teste intacto" >> "$OUT/alteracoes.txt";;
esac

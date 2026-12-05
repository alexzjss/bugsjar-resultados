#!/usr/bin/env bash
# Roda Jaguar 2 e Jaguar 1 em UM bug do Bugs.jar (sessão de nuvem do Claude).
# Uso: rodar_bug_jaguar.sh <lote> <projeto> <bug> <modulos>
#   <modulos>: "." = raiz; senão lista separada por vírgula (vira -pl ... -am).
#
# Etapas (um clone, uma compilação):
#   1. help:effective-pom do(s) módulo(s) e injeção do Jaguar 2 no pom.xml de cada módulo (injetar_jaguar2.py);
#   2. `mvn test dependency:build-classpath` (JDK 8, mesmas flags e fallbacks do rodar_bug.sh). Com módulo, roda
#      `-pl <mod> -am -DskipTests` e o pom do módulo tem skipTests=false: só os testes do módulo-alvo executam.
#      O listener do Jaguar 2 grava <módulo>/target/jaguar2.{csv,xml}. Se os testes rodaram e não saiu nada,
#      repete com o Surefire 2.22.2 forçado (versões antigas ignoram o listener);
#   3. Jaguar 1 (JaguarRunner + jacocoagent 0.7.6 em tcpserver, porta própria) sobre target/classes e
#      target/test-classes do módulo, com o classpath do dependency:build-classpath. Saída .jaguar/control-flow.xml.
# Saída completa em $REPO/resultados/nuvem/<lote>/<projeto>/<bug>/ e uma linha em resultados.csv do lote.
# Durante a execução tudo é gravado em $WORK/saida_<bug> (fora do repositório) e só vai para resultados/ no fim, já
# comprimido: o commit periódico do rodar_lote.sh nunca pega arquivo parcial (o log do Jaguar 1 em DEBUG passa de
# 100 MB no camel-core, acima do limite do GitHub, antes do gzip).
set -u
LOTE="$1"; P="$2"; B="$3"; MODS="${4:-.}"
REPO="${REPO:-$(cd "$(dirname "$0")/../.." && pwd)}"
WORK="${WORK:-/tmp/w}"
M2="${M2:-/tmp/m2}"
TIMEOUT_S="${TIMEOUT_S:-3600}"        # mvn com Jaguar 2 (cada tentativa)
J1_TIMEOUT_S="${J1_TIMEOUT_S:-10800}"  # Jaguar 1 (cada módulo; 1 h não bastava em 6 bugs do accumulo)
FINAL="$REPO/resultados/nuvem/${SAIDA:-$LOTE}/$P/$B"
OUT="$WORK/saida_$B"
CSV="$REPO/resultados/nuvem/${SAIDA:-$LOTE}/resultados.csv"
WT="$WORK/$B"
if [ -d /usr/lib/jvm/java-8-openjdk-amd64 ]; then export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64; export PATH="$JAVA_HOME/bin:$PATH"; fi

# ferramentas copiadas para um lugar que o BUILD_USER consegue ler
TOOLS=/tmp/jaguar_tools
if [ ! -f "$TOOLS/ok" ] || [ ! -f "$TOOLS/settings_nuvem.xml" ]; then
  mkdir -p "$TOOLS"
  mkdir -p "$TOOLS/asm91"; cp "$REPO"/ferramentas/jaguar2/asm91/*.jar "$TOOLS/asm91/"
  cp "$REPO/ferramentas/jaguar2/org.jacoco.agent-0.8.7-runtime.jar" "$REPO/ferramentas/jaguar1/jacocoagent.jar" \
     "$REPO/ferramentas/jaguar1/jaguar-core-1.0.0-jar-with-dependencies.jar" "$REPO/ferramentas/nuvem/settings_nuvem.xml" "$TOOLS/"
  chmod -R a+rX "$TOOLS"; touch "$TOOLS/ok"
fi
AG2="$TOOLS/org.jacoco.agent-0.8.7-runtime.jar"; AG1="$TOOLS/jacocoagent.jar"; JAG1="$TOOLS/jaguar-core-1.0.0-jar-with-dependencies.jar"

mkdir -p "$FINAL"
[ -f "$FINAL/result.json" ] && exit 0          # já feito (retomável)
mkdir "$FINAL/.claim" 2>/dev/null || exit 0     # reserva atômica (diretório vazio: o git ignora)
# log4j2: o SMTPAppenderTest usa uma porta SMTP fixa (dumbster). Com dois bugs na mesma máquina ele falha com
# BindException e trava até o timeout , e cada bug travado derruba o lote a cada reinício. Por isso, na mesma
# máquina, os bugs logging-log4j2 rodam um por vez (trava de arquivo) e com timeout de 2 h (TIMEOUT_S_LOG4J2).
if [ "$P" = logging-log4j2 ]; then
  exec 8>/tmp/jaguar_log4j2.lock
  flock 8
  TIMEOUT_S="${TIMEOUT_S_LOG4J2:-7200}"
fi
rm -rf "$OUT"; mkdir -p "$OUT/jaguar2" "$OUT/jaguar1"
inicio=$(date +%s)
rm -rf "$WT"
st=checkout_falhou; j2=nao_rodou; j1=nao_rodou
if git clone -q --depth 1 --branch "$B" "https://github.com/bugs-dot-jar/$P.git" "$WT" >"$OUT/checkout.log" 2>&1; then
  cd "$WT"
  . "$REPO/ferramentas/nuvem/ajustes_bug.sh"   # AJ_FLAGS (ex.: jackrabbit.version publicada no oak)
  # log4j2: SMTPAppenderTest usa porta fixa 8199 e trava com BindException (dumbster) mesmo rodando sozinho.
  # Troca só a porta na cópia de trabalho (não no repositório do bug); a troca fica registrada em alteracoes.txt.
  SMTPT=$(find . -name SMTPAppenderTest.java -path '*src/test*' | head -1)   # módulo: log4j-core (novo) ou core (antigo)
  if [ -n "$SMTPT" ] && grep -q 'PORT = "8199"' "$SMTPT"; then
    sed -i 's/PORT = "8199"/PORT = "18199"/' "$SMTPT"
    echo "SMTPAppenderTest: porta 8199 -> 18199 (BindException no dumbster; só na cópia de trabalho)" >> "$OUT/alteracoes.txt"
  fi
  [ -f .bugs-dot-jar/test-results.txt ] && gzip -c .bugs-dot-jar/test-results.txt > "$OUT/ref_test-results.txt.gz"
  [ -f .bugs-dot-jar/developer-patch.diff ] && cp .bugs-dot-jar/developer-patch.diff "$OUT/"
  if [ "$MODS" = "." ]; then MODLIST=("."); else IFS=',' read -r -a MODLIST <<< "$MODS"; fi
  ESC=(); SKIPF=()
  if [ "$MODS" != "." ]; then ESC=(-pl "$MODS" -am -DfailIfNoTests=false -Dsurefire.failIfNoSpecifiedTests=false -DskipTests=true); SKIPF=(--skiptests-false); fi
  export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Duser.language=en -Duser.country=US"
  export MAVEN_OPTS="${MAVEN_OPTS:--Xmx2g}"
  SETTINGS="$TOOLS/settings_nuvem.xml"   # cópia legível pelo BUILD_USER (o repositório pode estar em /root)
  J7="${J7:-/opt/jdk7/usr/lib/jvm/java-7-openjdk-amd64}"
  MVN38="${MVN38:-/opt/mvn38/apache-maven-3.8.8/bin/mvn}"
  RUNAS=()
  : > "$OUT/tentativas.txt"
  if [ -n "${BUILD_USER:-}" ] && [ "$(id -u)" = 0 ] && id "$BUILD_USER" >/dev/null 2>&1; then
    M2="${M2}_${BUILD_USER}"; mkdir -p "$M2"; chown "$BUILD_USER" "$M2"
    chown -R "$BUILD_USER" "$WT"
    RUNAS=(runuser -u "$BUILD_USER" -- env HOME="$(getent passwd "$BUILD_USER" | cut -d: -f6)" PATH="$PATH" \
           JAVA_HOME="${JAVA_HOME:-}" JAVA_TOOL_OPTIONS="$JAVA_TOOL_OPTIONS" MAVEN_OPTS="$MAVEN_OPTS")
    echo "0 Maven e Jaguar 1 como o usuário $BUILD_USER (não root)" > "$OUT/tentativas.txt"
  fi
  FLAGS=(-B -V -s "$SETTINGS" -Dmaven.repo.local="$M2" -Dmaven.test.failure.ignore=true
    -Drat.skip=true -Drat.ignoreErrors=true -Drat.numUnapprovedLicenses=100000 -Denforcer.skip=true -Dcheckstyle.skip=true -Dlicense.skip=true
    -Dmaven.javadoc.skip=true -Danimal.sniffer.skip=true -Dfindbugs.skip=true -Dpmd.skip=true -Djacoco.skip=true -Dclirr.skip=true -Dmaven.yuicompressor.skip=true "${AJ_FLAGS[@]}")

  # ---- 1. pom efetivo e injeção do Jaguar 2 ----
  PLARG=(); [ "$MODS" != "." ] && PLARG=(-pl "$MODS")
  timeout 600 "${RUNAS[@]}" mvn "${FLAGS[@]}" "${PLARG[@]}" org.apache.maven.plugins:maven-help-plugin:3.4.1:effective-pom \
    -Doutput="$WT/.jaguar-effective-pom.xml" > "$OUT/jaguar2/effective-pom.log" 2>&1
  [ -f "$WT/.jaguar-effective-pom.xml" ] && gzip -c "$WT/.jaguar-effective-pom.xml" > "$OUT/jaguar2/effective-pom.xml.gz"
  gzip -f "$OUT/jaguar2/effective-pom.log"
  # XMX_INICIAL=6g: bugs do oak que sabidamente estouram o heap já começam com -Xmx na JVM de teste (a 1ª tentativa sem ele leva até o timeout)
  INJ_XMX=(); [ -n "${XMX_INICIAL:-}" ] && INJ_XMX=("--argline-extra=-Xmx$XMX_INICIAL")   # forma com "=": o argparse trata "-Xmx..." solto como opção
  injetar() {  # injetar [--surefire-versao X]
    : > "$OUT/jaguar2/injecao.jsonl"; : > "$OUT/jaguar2/pom.diff"
    for m in "${MODLIST[@]}"; do
      [ -f "$m/pom.xml.orig" ] && cp "$m/pom.xml.orig" "$m/pom.xml" || cp "$m/pom.xml" "$m/pom.xml.orig"
      EF=(); [ -f "$WT/.jaguar-effective-pom.xml" ] && EF=(--efetivo "$WT/.jaguar-effective-pom.xml")
      CLS="$WT/$m/target/classes"
      # vários módulos (ACCUMULO-3077: patch em server/base e server/tserver, teste que falha em `test`): o teste do módulo `test` cobre as classes dos
      # outros módulos, então jaguar2.classesDirs (lista com ':') leva as classes de TODOS os módulos da lista, o próprio primeiro
      if [ "${#MODLIST[@]}" -gt 1 ]; then for o in "${MODLIST[@]}"; do [ "$o" != "$m" ] && CLS="$CLS:$WT/$o/target/classes"; done; fi

      CLS="$WT/$m/target/classes"   # J2_EXTRA_MOD/J2_CLASSES_EXTRA (ajustes_bug.sh): o teste que falha roda num módulo e o patch está em outros
      if [ "$m" = "${J2_EXTRA_MOD:-}" ]; then for x in ${J2_CLASSES_EXTRA//:/ }; do CLS="$CLS:$WT/$x"; done; fi
      python3 "$REPO/ferramentas/nuvem/injetar_jaguar2.py" "$m/pom.xml" "$AG2" "$CLS" \
        --destfile "$WT/$m/target/jacoco.exec" "${EF[@]}" "${SKIPF[@]}" "${INJ_XMX[@]}" "$@" >> "$OUT/jaguar2/injecao.jsonl" 2>>"$OUT/jaguar2/injecao.err"
      diff -u "$m/pom.xml.orig" "$m/pom.xml" | sed "1,2s#$WT/##" >> "$OUT/jaguar2/pom.diff"
      [ -n "${RUNAS[*]}" ] && chown "$BUILD_USER" "$m/pom.xml"
    done
  }
  injetar

  # ---- 2. Maven com Jaguar 2 ----
  rodar_mvn() {  # rodar_mvn <mvn> [args extras...]
    local m="$1"; shift
    [ "${#EXTRA[@]}" -gt 0 ] && export LC_ALL=C.UTF-8   # javac 7 forkado: nomes de arquivo não-ASCII (wicket)
    timeout "$TIMEOUT_S" "${RUNAS[@]}" "$m" "${FLAGS[@]}" "$@" "${ESC[@]}" \
      ${MVN_FASE:-test} dependency:build-classpath -Dmdep.outputFile=target/jaguar-cp.txt > "$OUT/maven.log" 2>&1
    rc=$?
    pkill -9 -f "$WT/" 2>/dev/null; sleep 1   # JVMs do Surefire órfãs
  }
  falhou() { [ $rc -ne 124 ] && ! grep -q "BUILD SUCCESS" "$OUT/maven.log"; }
  guarda_log() { gzip -c "$OUT/maven.log" > "$OUT/$1"; }
  tem_relatorio() { for m in "${MODLIST[@]}"; do ls "$m"/target/surefire-reports/TEST-*.xml >/dev/null 2>&1 && return 0; done; return 1; }
  tem_j2() { for m in "${MODLIST[@]}"; do [ -s "$m/target/jaguar2.csv" ] && [ "$(wc -l < "$m/target/jaguar2.csv")" -ge 1 ] && return 0; done; return 1; }
  t0=$(date +%s)
  MVN=mvn; EXTRA=()
  echo "1 mvn3.9 javac8 + Jaguar 2" >> "$OUT/tentativas.txt"
  rodar_mvn $MVN
  if falhou && [ -x "$MVN38" ] && grep -q "A required class was missing.*org/codehaus/plexus/util" "$OUT/maven.log"; then
    guarda_log maven_mvn39.log.gz; MVN="$MVN38"
    echo "2 mvn3.8 javac8 (plexus-utils ausente no Maven 3.9)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN
  fi
  if falhou && [ -x "$J7/bin/javac" ] && grep -qE "COMPILATION ERROR|Compilation failure" "$OUT/maven.log"; then
    guarda_log maven_javac8.log.gz; EXTRA=(-Dmaven.compiler.fork=true -Dmaven.compiler.executable="$J7/bin/javac" -Dmaven.compiler.source=1.5 -Dmaven.compiler.target=1.5)
    echo "3 $MVN + javac7 (erro de compilação no javac 8)" >> "$OUT/tentativas.txt"
    LC_ALL=C.UTF-8 rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # testes rodaram mas o listener não gravou nada, ou o Surefire do projeto quebrou ao carregar o listener/agente
  # (ex.: 2.17 instancia o listener no processo do Maven): repete com o Surefire 2.22.2
  erro_j2() { ! grep -q "BUILD SUCCESS" "$OUT/maven.log" && grep -q -E 'jaguar2|org/jacoco/agent/rt|JaguarJUnitRunListener' "$OUT/maven.log"; }
  if [ $rc -ne 124 ] && { { tem_relatorio && ! tem_j2; } || erro_j2; } && ! grep -q '"surefire_versao_forcada": "2.22.2"' "$OUT/jaguar2/injecao.jsonl"; then
    guarda_log maven_surefire_projeto.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_surefire_projeto.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    echo "4 $MVN + Surefire 2.22.2 forçado (o do projeto não gerou saída do Jaguar 2 ou quebrou com ele)" >> "$OUT/tentativas.txt"
    injetar --surefire-versao 2.22.2
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  ASMARG=()
  # 5. conflito de ASM: dependência antiga do projeto (asm 3.x, em accumulo/flink/log4j2...) no classpath de teste faz o JaCoCo 0.8.7
  #    (ASM 9) lançar IncompatibleClassChangeError e o ranking/matriz sair vazio. O ASM 9.1 no bootclasspath da JVM de teste (JDK 8,
  #    -Xbootclasspath/a no argLine do Surefire) vence o ASM do classpath. Prova: resultados/nuvem/jaguar_u20 (ACCUMULO-2713).
  asm_conflito() { grep -q -E 'IncompatibleClassChangeError|has interface org\.objectweb\.asm|Error while analyzing' "$OUT/maven.log" "$OUT/maven_surefire_projeto.log" 2>/dev/null; }
  if [ $rc -ne 124 ] && ! tem_j2 && tem_relatorio && [ -d "$TOOLS/asm91" ] && { asm_conflito || zcat "$OUT"/maven_surefire_projeto.log.gz 2>/dev/null | grep -q -E 'IncompatibleClassChangeError|Error while analyzing'; }; then
    guarda_log maven_asm_conflito.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_asm_conflito.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    ASMBCP=$(ls "$TOOLS"/asm91/*.jar | paste -sd:)
    ASMARG=(--asm-bootcp "$ASMBCP")
    injetar --surefire-versao 2.22.2 "${ASMARG[@]}"   # no argLine do Surefire: só a JVM de teste (JAVA_TOOL_OPTIONS não chegou ao fork)
    echo "5 $MVN + ASM 9.1 no bootclasspath da JVM de teste (conflito de ASM do projeto com o JaCoCo)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # 6. heap: o agente do JaCoCo + a cobertura por teste estouram o heap padrão (1/4 da RAM) em ~13 bugs do oak ("Java heap space" / "GC overhead
  #    limit exceeded"). Repete uma vez com -Xmx${OOM_XMX:-6g} na JVM de teste (rode esses bugs com 1 worker: 3 workers x 6 GB não cabem em 15 GB).
  if [ $rc -ne 124 ] && ! tem_j2 && [ -z "${OOM_JA:-}" ] && [ -z "${XMX_INICIAL:-}" ] && grep -q -E 'java\.lang\.OutOfMemoryError' "$OUT/maven.log"; then
    OOM_JA=1; guarda_log maven_oom.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_oom.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    injetar --surefire-versao 2.22.2 "${ASMARG[@]}" "--argline-extra=-Xmx${OOM_XMX:-6g}"
    echo "6 $MVN + -Xmx${OOM_XMX:-6g} na JVM de teste (OutOfMemoryError com o agente de cobertura)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # 7. heap + conflito de ASM juntos (FLINK-1705): o passo 6 repete só com -Xmx e, se o passo 5 não rodou antes (o log da tentativa 4 só mostrava o
  #    OutOfMemoryError), o "Error while analyzing" do ASM antigo reaparece e o ranking sai vazio. Repete com ASM 9.1 e o mesmo -Xmx.
  if [ $rc -ne 124 ] && ! tem_j2 && tem_relatorio && [ -d "$TOOLS/asm91" ] && [ ${#ASMARG[@]} -eq 0 ] && asm_conflito; then
    guarda_log maven_asm_depois_oom.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_asm_depois_oom.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    ASMARG=(--asm-bootcp "$(ls "$TOOLS"/asm91/*.jar | paste -sd:)")
    X7=(); [ -n "${OOM_JA:-}" ] && X7=("--argline-extra=-Xmx${OOM_XMX:-6g}"); [ -n "${XMX_INICIAL:-}" ] && X7=("--argline-extra=-Xmx$XMX_INICIAL")
    injetar --surefire-versao 2.22.2 "${ASMARG[@]}" "${X7[@]}"
    echo "7 $MVN + ASM 9.1 no bootclasspath ${X7[*]:+e ${X7[*]#--argline-extra=} }(conflito de ASM depois do passo 6)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # 8. PowerMock (ACCUMULO-3383, FLINK-2802): o MockClassLoader define as classes sem CodeSource e o agente do JaCoCo, por padrão, não instrumenta classe
  #    sem localização: o teste roda, mas nenhuma classe do módulo tem probe marcado, o teste que falha não cobre linha nenhuma e o jaguar2.csv sai vazio
  #    (o Jaguar 2 só lista linhas cobertas por teste que falha). `inclnolocationclasses=true` instrumenta essas classes. Só quando o módulo usa PowerMock.
  usa_powermock() { for m in "${MODLIST[@]}"; do grep -rqs -E 'PowerMockRunner|org\.powermock' "$m/src/test" && return 0; done; return 1; }
  if [ $rc -ne 124 ] && ! tem_j2 && tem_relatorio && usa_powermock; then
    guarda_log maven_antes_powermock.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_antes_powermock.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    X8=(); [ -n "${XMX_INICIAL:-}" ] && X8=("--argline-extra=-Xmx$XMX_INICIAL"); [ -n "${OOM_JA:-}" ] && X8=("--argline-extra=-Xmx${OOM_XMX:-6g}")
    injetar --surefire-versao 2.22.2 "${ASMARG[@]}" "${X8[@]}" --agent-opts inclnolocationclasses=true
    echo "8 $MVN + agente JaCoCo com inclnolocationclasses=true (testes com PowerMock: classes sem CodeSource não eram instrumentadas)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # 9. fixture compartilhado (OAK-1789, OAK-2047): no oak-upgrade a cópia do repositório (RepositoryUpgrade.copy, onde está o patch) roda no @Before do
  #    PRIMEIRO teste da classe e fica num campo estático; os outros testes só leem. Como o Jaguar 2 zera a cobertura a cada testStarted, o teste que
  #    falha (lê o resultado) não cobre linha do módulo e o jaguar2.csv sai vazio. Na cópia de trabalho a fixture passa a ser refeita a cada teste
  #    (semântica igual, mais lento); fica registrado em alteracoes.txt. Só quando o Jaguar 2 saiu vazio.
  FIXT=$(find . -name AbstractRepositoryUpgradeTest.java -path '*src/test*' | head -1)
  if [ $rc -ne 124 ] && ! tem_j2 && tem_relatorio && [ -n "$FIXT" ] && grep -q 'if (targetRepository == null) {' "$FIXT"; then
    guarda_log maven_antes_fixture.log.gz
    for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_antes_fixture.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
    sed -i 's/if (targetRepository == null) {/if (true) { \/\/ [jaguar] fixture refeita a cada teste (antes: só no primeiro teste da classe)/' "$FIXT"
    echo "AbstractRepositoryUpgradeTest: 'if (targetRepository == null)' -> 'if (true)': a cópia do repositório (RepositoryUpgrade.copy) passa a rodar no @Before de cada teste, não só do primeiro da classe (só na cópia de trabalho)" >> "$OUT/alteracoes.txt"
    [ -n "${RUNAS[*]}" ] && chown "$BUILD_USER" "$FIXT"
    X9=(); [ -n "${XMX_INICIAL:-}" ] && X9=("--argline-extra=-Xmx$XMX_INICIAL"); [ -n "${OOM_JA:-}" ] && X9=("--argline-extra=-Xmx${OOM_XMX:-6g}")
    injetar --surefire-versao 2.22.2 "${ASMARG[@]}" "${X9[@]}"
    echo "9 $MVN + fixture do oak-upgrade refeita a cada teste (o teste que falha não cobria o módulo: a cópia rodava só no 1º teste da classe)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
  fi
  # 10. várias execuções do Surefire (LOG4J2-1058/1061/410/793...: default-tests + test-optional): cada execução é uma JVM e o listener grava
  #     target/jaguar2.csv no fim dela, então a última execução apagava a do teste que falha (jaguar2.csv vazio, "pass=1 fail=0"). Repete rodando só
  #     as execuções em cujo bloco do log há teste com falha/erro (as demais ficam com skip=true; o conjunto de testes rodado diminui, registrado).
  if [ $rc -ne 124 ] && ! tem_j2 && tem_relatorio; then
    EXF=$(python3 "$REPO/ferramentas/nuvem/execucoes_falhas.py" "$OUT/maven.log"); EXF_F="${EXF%%|*}"; EXF_R="${EXF##*|}"
    if [ -n "$EXF_F" ] && [ "$EXF_F" != "$EXF_R" ]; then
      guarda_log maven_antes_execucoes.log.gz
      for m in "${MODLIST[@]}"; do tar -czf "$OUT/surefire-reports_antes_execucoes.tar.gz" "$m/target/surefire-reports" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
      X10=(); [ -n "${XMX_INICIAL:-}" ] && X10=("--argline-extra=-Xmx$XMX_INICIAL"); [ -n "${OOM_JA:-}" ] && X10=("--argline-extra=-Xmx${OOM_XMX:-6g}")
      injetar --surefire-versao 2.22.2 "${ASMARG[@]}" "${X10[@]}" "--exec-so=$EXF_F"
      echo "10 $MVN + só as execuções do Surefire com teste que falha ($EXF_F; rodaram: $EXF_R): o csv da última execução sobrescrevia o das outras" >> "$OUT/tentativas.txt"
      echo "Jaguar 2 só nas execuções do Surefire com falha ($EXF_F), sem as outras ($EXF_R): o listener sobrescreve jaguar2.csv a cada JVM" >> "$OUT/alteracoes.txt"
      rodar_mvn $MVN "${EXTRA[@]}"
    fi
  fi
  # 10. (corr6_e, LOG4J2-56) teste que falha só por exceção que sai do método (LevelTest.testDefault: Level.valueOf lança IllegalArgumentException).
  #    O JaCoCo só grava probe na saída normal (return/athrow) do método; exceção vinda de um método chamado não marca nada, e o enum Level já
  #    foi inicializado por testes anteriores na JVM única (o <clinit> era a única parte cobrível). Resultado: o teste que falha não cobre linha
  #    e o jaguar2.csv sai vazio. Repete SÓ os métodos de teste que falham (-Dtest=Classe#metodo), numa JVM nova: o teste que falha passa a
  #    inicializar o enum (cobre o <clinit> de Level; com a classe inteira a ordem dos métodos varia e o outro teste pode inicializar primeiro). O log e os relatórios da suíte completa ficam como resultado do Maven; a repetição fica em
  #    maven_so_falhando.log.gz. Só quando J2_SO_FALHANDO=1 (ajustes_bug.sh) e o Jaguar 2 saiu vazio.
  if [ $rc -ne 124 ] && [ -n "${J2_SO_FALHANDO:-}" ] && ! tem_j2 && tem_relatorio; then
    CLS=$(for m in "${MODLIST[@]}"; do python3 - "$m"/target/surefire-reports/TEST-*.xml <<'PYEOF'
import sys, xml.etree.ElementTree as ET
out = set()
for f in sys.argv[1:]:
    try: root = ET.parse(f).getroot()
    except Exception: continue
    for tc in root.iter('testcase'):
        if tc.find('failure') is not None or tc.find('error') is not None:
            out.add(tc.get('classname', '').split('.')[-1] + '#' + tc.get('name', '').split('(')[0])
print('\n'.join(sorted(out)))
PYEOF
    done | paste -sd+)
    if [ -n "$CLS" ]; then
      cp "$OUT/maven.log" "$OUT/maven_suite_completa.log"
      for m in "${MODLIST[@]}"; do cp -a "$m/target/surefire-reports" "$WT/.surefire-completo_$(echo "$m" | tr '/' '_')" 2>/dev/null; rm -rf "$m/target/surefire-reports"; done
      echo "10 $MVN + só os métodos de teste que falham (-Dtest=$CLS): o teste que falha sai por exceção e, na suíte completa, não cobre linha (JaCoCo não marca probe em saída por exceção; enum já inicializado)" >> "$OUT/tentativas.txt"
      rodar_mvn $MVN "${EXTRA[@]}" -Dtest="$CLS"
      gzip -c "$OUT/maven.log" > "$OUT/maven_so_falhando.log.gz"
      if tem_j2; then
        cp "$OUT/maven_suite_completa.log" "$OUT/maven.log"
        for m in "${MODLIST[@]}"; do rm -rf "$m/target/surefire-reports"; cp -a "$WT/.surefire-completo_$(echo "$m" | tr '/' '_')" "$m/target/surefire-reports" 2>/dev/null; done
        echo "jaguar2.csv/xml vêm da repetição só com as classes que falham ($CLS); tests.tsv, surefire-reports e maven.log são da suíte completa" >> "$OUT/alteracoes.txt"
      fi
    fi
  fi
  mvn_s=$(( $(date +%s) - t0 ))
  if [ $rc -eq 124 ]; then st=timeout
  elif grep -q "BUILD SUCCESS" "$OUT/maven.log"; then st=ok
  else st=falha_build; fi
  # um teste por linha, a partir dos XML do Surefire (modulo, classe, metodo, P/F/E/S, tempo)
  find . -path '*/target/surefire-reports/TEST-*.xml' -print0 2>/dev/null | \
    xargs -0 -r python3 "$REPO/ferramentas/nuvem/surefire_tsv.py" > "$OUT/tests.tsv" 2>/dev/null
  find . -path '*/target/surefire-reports/*' -type f -print0 2>/dev/null | tar --null -czf "$OUT/surefire-reports.tar.gz" -T - 2>/dev/null
  [ "$st" = ok ] && [ ! -s "$OUT/tests.tsv" ] && st=sem_testes

  # saídas do Jaguar 2 (arquivos >= 1 MB vão comprimidos)
  guarda() {  # guarda <origem> <destino_sem_gz>
    [ -f "$1" ] || return 1
    if [ "$(stat -c %s "$1")" -ge 1048576 ]; then gzip -c "$1" > "$2.gz"; else cp "$1" "$2"; fi
  }
  for m in "${MODLIST[@]}"; do
    suf=""; [ ${#MODLIST[@]} -gt 1 ] && suf="_$(echo "$m" | tr '/' '_')"
    # (corr5_e) wicket-datetime: um teste troca o Locale padrão da JVM única (decimal com vírgula) e o Jaguar 2 grava o score como
    # "0,353553" (8 campos). Normaliza para ponto (só o último campo); o arquivo original fica em jaguar2.original_locale_virgula.txt
    if [ -s "$m/target/jaguar2.csv" ] && awk -F, 'NF==8{f=1} END{exit !f}' "$m/target/jaguar2.csv"; then
      cp "$m/target/jaguar2.csv" "$OUT/jaguar2/jaguar2.original_locale_virgula$suf.txt"
      awk -F, 'BEGIN{OFS=","} NF==8{ $7=$7"."$8; NF=7 } {print}' "$OUT/jaguar2/jaguar2.original_locale_virgula$suf.txt" > "$m/target/jaguar2.csv"
      echo "jaguar2.csv: score com vírgula decimal (Locale trocado por teste) normalizado para ponto; original em jaguar2.original_locale_virgula$suf.txt" >> "$OUT/alteracoes.txt"
    fi
    guarda "$m/target/jaguar2.csv" "$OUT/jaguar2/jaguar2$suf.csv"
    guarda "$m/target/jaguar2.xml" "$OUT/jaguar2/jaguar2$suf.xml"
    guarda "$m/target/jacoco.exec" "$OUT/jaguar2/jacoco$suf.exec"
  done
  if tem_j2; then j2=ok
  elif [ "$st" = timeout ]; then j2=timeout
  elif tem_relatorio; then j2=sem_saida
  elif [ "$st" = falha_build ]; then j2=falha_build
  else j2=sem_testes; fi
  grep -n -E 'jaguar2|JaguarJUnitRunListener|jacoco' "$OUT/maven.log" | head -200 > "$OUT/jaguar2/mensagens_maven.txt"

  # ---- 3. Jaguar 1 ----
  t1=$(date +%s); j1s=()
  # porta TCP própria (vários workers no mesmo container)
  PORTA=""; for p in $(seq 6301 6399); do mkdir "/tmp/jaguar1_porta_$p" 2>/dev/null && { PORTA=$p; break; }; done
  i=0
  for m in "${MODLIST[@]}"; do
    i=$((i+1)); MD="$WT/$m"; MD="${MD%/.}"
    if [ ! -d "$MD/target/classes" ] || [ ! -d "$MD/target/test-classes" ]; then j1s+=(sem_classes); continue; fi
    # JAGUAR_EXCLUI (ajustes_bug.sh): classes de teste que travam com uma JVM só; o JaguarRunner as achava em test-classes mesmo fora da
    # lista (SocketReconnectTest no LOG4J2-147/378/470). Remove os .class só da cópia de trabalho (código-fonte do teste intacto).
    if [ -n "${JAGUAR_EXCLUI:-}" ]; then
      for pad in ${JAGUAR_EXCLUI//,/ }; do
        n=$(basename "$pad" .java); find "$MD/target/test-classes" -name "$n*.class" -print -delete >> "$OUT/alteracoes.txt" 2>/dev/null
      done
      echo "(.class removidos de test-classes antes do Jaguar 1: lista acima)" >> "$OUT/alteracoes.txt"
    fi
    # testes: as classes que o Surefire executou neste módulo; sem relatório, *Test.class
    lst="$MD/target/jaguar1-tests.txt"
    if ls "$MD"/target/surefire-reports/TEST-*.xml >/dev/null 2>&1; then
      ls "$MD"/target/surefire-reports/TEST-*.xml | sed 's#.*/TEST-##; s#\.xml$##' | sort -u > "$lst"
    else
      (cd "$MD/target/test-classes" && find . -name '*Test.class' ! -name '*$*' | sed 's#^\./##; s#\.class$##; s#/#.#g') > "$lst"
    fi
    cp "$lst" "$OUT/jaguar1/testes$i.txt"
    dep=""; [ -f "$MD/target/jaguar-cp.txt" ] && dep=$(tr ':' '\n' < "$MD/target/jaguar-cp.txt" | grep -v -E '/br/usp/each/saeg/jaguar2|/org/jacoco/' | paste -sd:)
    sib=$(find "$WT" \( -path '*/target/classes' -o -path '*/target/test-classes' \) -type d ! -path "$MD/target/classes" ! -path "$MD/target/test-classes" 2>/dev/null | paste -sd:)
    # (corr5_e) inclui target/test-classes dos módulos irmãos: o dependency:build-classpath não traz o test-jar de um módulo do mesmo reactor
    # (WICKET-5102 usa WicketTesterScope, de wicket-core/test-classes; sem ele o JUnit dá initializationError e o XML sai sem requirements)
    CP="$MD/target/classes:$MD/target/test-classes:$JAG1:$AG1:$dep:$sib"
    # (corr5_e) J1_JUNIT_PROJETO=1 (ajustes_bug.sh): o JUnit 4.11 embutido no jar do Jaguar 1 vence o do projeto e rejeita @Rule static
    # (WICKET-5102 compila e roda com 4.10: "The @Rule 'scope' must not be static" -> initializationError). Põe o junit do projeto à frente.
    if [ -n "${J1_JUNIT_PROJETO:-}" ]; then
      _jj=$(echo "$dep" | tr ':' '\n' | grep -E '/junit/junit/[^/]+/junit-[^/]*\.jar$' | head -1)
      [ -n "$_jj" ] && CP="$_jj:$CP" && echo "junit do projeto à frente no classpath do Jaguar 1: $_jj" >> "$OUT/alteracoes.txt"
    fi
    # variáveis de ambiente do Surefire (<environmentVariables> do pom efetivo): o Maven as passa ao JVM dos testes e o Jaguar 1
    # roda o JUnit direto. ACCUMULO-*: sem ACCUMULO_HOME=../.. o AccumuloClassLoader monitora /lib/ext (não existe), o
    # AccumuloFilesystemAlterationMonitor morre com NPE e o 1º teste que carrega classe espera para sempre (corr4-j1accumulo).
    ENVJ=(); [ -f "$WT/.jaguar-effective-pom.xml" ] && while IFS= read -r kv; do [ -n "$kv" ] && ENVJ+=("$kv"); done \
      < <(python3 "$REPO/ferramentas/nuvem/env_surefire.py" "$WT/.jaguar-effective-pom.xml" "$MD" 2>/dev/null)
    printf '%s\n' "${ENVJ[@]}" > "$OUT/jaguar1/ambiente$i.txt"
    echo "$CP" | tr ':' '\n' > "$OUT/jaguar1/classpath$i.txt"
    echo "env ${ENVJ[*]:-} java -Djaguar.port$PORTA -javaagent:$AG1=output=tcpserver,port=$PORTA -cp <classpath$i.txt> br.usp.each.saeg.jaguar.core.cli.JaguarRunner --outputType F --output control-flow-$i --logLevel INFO --projectDir $MD --classesDir $MD/target/classes --testsDir $MD/target/test-classes --testsListFile $lst" > "$OUT/jaguar1/comando$i.txt"
    ( cd "$MD" && timeout "$J1_TIMEOUT_S" "${RUNAS[@]}" env "${ENVJ[@]}" java -Djaguar.port="$PORTA" -javaagent:"$AG1"=output=tcpserver,port="$PORTA" \
        -cp "$CP" br.usp.each.saeg.jaguar.core.cli.JaguarRunner --outputType F --output "control-flow-$i" --logLevel INFO \
        --projectDir "$MD" --classesDir "$MD/target/classes" --testsDir "$MD/target/test-classes" --testsListFile "$lst" ) \
        > "$OUT/jaguar1/jaguar1_$i.log" 2>&1
    jrc=$?
    pkill -9 -f "jaguar.port=$PORTA " 2>/dev/null
    gzip -f "$OUT/jaguar1/jaguar1_$i.log"
    if guarda "$MD/.jaguar/control-flow-$i.xml" "$OUT/jaguar1/control-flow-$i.xml"; then j1s+=(ok)
    elif [ $jrc -eq 124 ]; then j1s+=(timeout)
    else j1s+=("sem_saida_rc$jrc"); fi
  done
  [ -n "$PORTA" ] && rmdir "/tmp/jaguar1_porta_$PORTA" 2>/dev/null
  j1_s=$(( $(date +%s) - t1 ))
  if printf '%s\n' "${j1s[@]}" | grep -qx ok; then j1=ok; else j1=$(printf '%s,' "${j1s[@]}"); j1=${j1%,}; fi
fi
fim=$(date +%s)
segundos=$(( fim - inicio ))

python3 "$REPO/ferramentas/nuvem/resumo_bug_jaguar.py" "$OUT" "$P" "$B" "$MODS" "$st" "${rc:-}" "$segundos" "${mvn_s:-}" \
  "${j2}" "${j1}" "${j1_s:-}" "$CSV"
[ -f "$OUT/maven.log" ] && gzip -f "$OUT/maven.log"
# convenção do repositório: arquivo de 1 MB ou mais vai em .gz (conteúdo original, byte a byte)
find "$OUT" -type f -size +1023k ! -name '*.gz' -exec gzip -f {} \;
# move para o repositório; result.json por último (ele marca o bug como concluído)
mv "$OUT/result.json" "$WORK/result_$B.json" 2>/dev/null
cp -r "$OUT/." "$FINAL/" && mv "$WORK/result_$B.json" "$FINAL/result.json" 2>/dev/null
rm -rf "$OUT"
rmdir "$FINAL/.claim" 2>/dev/null
cd / && rm -rf "$WT"
exit 0

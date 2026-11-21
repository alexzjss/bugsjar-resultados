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
J1_TIMEOUT_S="${J1_TIMEOUT_S:-3600}"  # Jaguar 1 (cada módulo)
FINAL="$REPO/resultados/nuvem/$LOTE/$P/$B"
OUT="$WORK/saida_$B"
CSV="$REPO/resultados/nuvem/$LOTE/resultados.csv"
WT="$WORK/$B"
if [ -d /usr/lib/jvm/java-8-openjdk-amd64 ]; then export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64; export PATH="$JAVA_HOME/bin:$PATH"; fi

# ferramentas copiadas para um lugar que o BUILD_USER consegue ler
TOOLS=/tmp/jaguar_tools
if [ ! -f "$TOOLS/ok" ] || [ ! -f "$TOOLS/settings_nuvem.xml" ]; then
  mkdir -p "$TOOLS"
  cp "$REPO/ferramentas/jaguar2/org.jacoco.agent-0.8.7-runtime.jar" "$REPO/ferramentas/jaguar1/jacocoagent.jar" \
     "$REPO/ferramentas/jaguar1/jaguar-core-1.0.0-jar-with-dependencies.jar" "$REPO/ferramentas/nuvem/settings_nuvem.xml" "$TOOLS/"
  chmod -R a+rX "$TOOLS"; touch "$TOOLS/ok"
fi
AG2="$TOOLS/org.jacoco.agent-0.8.7-runtime.jar"; AG1="$TOOLS/jacocoagent.jar"; JAG1="$TOOLS/jaguar-core-1.0.0-jar-with-dependencies.jar"

mkdir -p "$FINAL"
[ -f "$FINAL/result.json" ] && exit 0          # já feito (retomável)
mkdir "$FINAL/.claim" 2>/dev/null || exit 0     # reserva atômica (diretório vazio: o git ignora)
rm -rf "$OUT"; mkdir -p "$OUT/jaguar2" "$OUT/jaguar1"
inicio=$(date +%s)
rm -rf "$WT"
st=checkout_falhou; j2=nao_rodou; j1=nao_rodou
if git clone -q --depth 1 --branch "$B" "https://github.com/bugs-dot-jar/$P.git" "$WT" >"$OUT/checkout.log" 2>&1; then
  cd "$WT"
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
    -Dmaven.javadoc.skip=true -Danimal.sniffer.skip=true -Dfindbugs.skip=true -Dpmd.skip=true -Djacoco.skip=true -Dclirr.skip=true -Dmaven.yuicompressor.skip=true)

  # ---- 1. pom efetivo e injeção do Jaguar 2 ----
  PLARG=(); [ "$MODS" != "." ] && PLARG=(-pl "$MODS")
  timeout 600 "${RUNAS[@]}" mvn "${FLAGS[@]}" "${PLARG[@]}" org.apache.maven.plugins:maven-help-plugin:3.4.1:effective-pom \
    -Doutput="$WT/.jaguar-effective-pom.xml" > "$OUT/jaguar2/effective-pom.log" 2>&1
  [ -f "$WT/.jaguar-effective-pom.xml" ] && gzip -c "$WT/.jaguar-effective-pom.xml" > "$OUT/jaguar2/effective-pom.xml.gz"
  gzip -f "$OUT/jaguar2/effective-pom.log"
  XMXF=(); [ -n "${JAGUAR_XMX:-}" ] && XMXF=(--xmx "$JAGUAR_XMX")   # heap maior só para o Jaguar 2 (ver RESUMO)
  injetar() {  # injetar [--surefire-versao X]
    : > "$OUT/jaguar2/injecao.jsonl"; : > "$OUT/jaguar2/pom.diff"
    for m in "${MODLIST[@]}"; do
      [ -f "$m/pom.xml.orig" ] && cp "$m/pom.xml.orig" "$m/pom.xml" || cp "$m/pom.xml" "$m/pom.xml.orig"
      EF=(); [ -f "$WT/.jaguar-effective-pom.xml" ] && EF=(--efetivo "$WT/.jaguar-effective-pom.xml")
      python3 "$REPO/ferramentas/nuvem/injetar_jaguar2.py" "$m/pom.xml" "$AG2" "$WT/$m/target/classes" \
        --destfile "$WT/$m/target/jacoco.exec" "${EF[@]}" "${SKIPF[@]}" "${XMXF[@]}" "$@" >> "$OUT/jaguar2/injecao.jsonl" 2>>"$OUT/jaguar2/injecao.err"
      diff -u "$m/pom.xml.orig" "$m/pom.xml" | sed "1,2s#$WT/##" >> "$OUT/jaguar2/pom.diff"
      [ -n "${RUNAS[*]}" ] && chown "$BUILD_USER" "$m/pom.xml"
    done
  }
  injetar
  # ids das execuções do Surefire nos poms injetados (união dos módulos): uma rodada do Maven por id
  EXEC_IDS=()
  while IFS= read -r eid; do [ -n "$eid" ] && EXEC_IDS+=("$eid"); done < <(python3 "$REPO/ferramentas/nuvem/surefire_execucoes.py" $(for m in "${MODLIST[@]}"; do echo "$m/pom.xml"; done))
  [ ${#EXEC_IDS[@]} -eq 0 ] && EXEC_IDS=(default)
  echo "execuções do Surefire (uma rodada cada): ${EXEC_IDS[*]}" >> "$OUT/tentativas.txt"

  # ---- 2. Maven com Jaguar 2 ----
  # Cada execução do Surefire (ex.: default-test, default-tests, test-optional) é uma rodada do Maven com só ela
  # ligada (-Djaguar2.skip.<id>=false; as outras =true). Assim cada JVM grava o seu jaguar2.csv antes da próxima,
  # e os espectros são somados no fim (merge_jaguar2_csv.py). Com uma execução só, é uma rodada, como antes.
  rodar_mvn() {  # rodar_mvn <mvn> [args extras...]
    local m="$1"; shift
    local k id ok=1 t124=0 rci
    local rodadas=("${EXEC_IDS[@]}")
    for mm in "${MODLIST[@]}"; do rm -f "$mm"/target/jaguar2-run-*.csv "$mm"/target/jaguar2-run-*.xml "$mm"/target/jaguar2.csv "$mm"/target/jaguar2.xml; done
    for id in "${rodadas[@]}"; do
      local sk=()
      for k in "${EXEC_IDS[@]}"; do if [ "$k" = "$id" ]; then sk+=("-Djaguar2.skip.$k=false"); else sk+=("-Djaguar2.skip.$k=true"); fi; done
      timeout "$TIMEOUT_S" "${RUNAS[@]}" "$m" "${FLAGS[@]}" "$@" "${sk[@]}" "${ESC[@]}" \
        test dependency:build-classpath -Dmdep.outputFile=target/jaguar-cp.txt > "$OUT/maven_rodada_$id.log" 2>&1
      rci=$?; [ $rci -eq 124 ] && t124=1
      grep -q "BUILD SUCCESS" "$OUT/maven_rodada_$id.log" || ok=0
      if [ ${#rodadas[@]} -gt 1 ]; then
        for mm in "${MODLIST[@]}"; do for f in jaguar2.csv jaguar2.xml; do
          [ -f "$mm/target/$f" ] && mv "$mm/target/$f" "$mm/target/${f%.*}-run-$id.${f##*.}"; done; done
      fi
      pkill -9 -f "$WT/" 2>/dev/null; sleep 1   # JVMs do Surefire órfãs
    done
    : > "$OUT/maven.log"
    for id in "${rodadas[@]}"; do echo "=== rodada Surefire: $id ===" >> "$OUT/maven.log"; cat "$OUT/maven_rodada_$id.log" >> "$OUT/maven.log"; done
    if [ ${#rodadas[@]} -gt 1 ]; then
      for mm in "${MODLIST[@]}"; do
        runs=(); for id in "${rodadas[@]}"; do [ -f "$mm/target/jaguar2-run-$id.csv" ] && runs+=("$mm/target/jaguar2-run-$id.csv"); done
        [ ${#runs[@]} -gt 0 ] && python3 "$REPO/ferramentas/nuvem/merge_jaguar2_csv.py" "$mm/target/jaguar2.csv" "${runs[@]}"
      done
      [ $ok -eq 1 ] && echo "BUILD SUCCESS (todas as rodadas Surefire)" >> "$OUT/maven.log" || echo "BUILD FAILURE (alguma rodada Surefire falhou)" >> "$OUT/maven.log"
    fi
    rc=$t124; [ $t124 -eq 1 ] && rc=124
    [ $t124 -eq 0 ] && [ $ok -eq 0 ] && rc=1
  }
  falhou() { [ $rc -ne 124 ] && ! grep -q "BUILD SUCCESS" "$OUT/maven.log"; }
  guarda_log() { gzip -c "$OUT/maven.log" > "$OUT/$1"; }
  tem_relatorio() { for m in "${MODLIST[@]}"; do ls "$m"/target/surefire-reports/TEST-*.xml >/dev/null 2>&1 && return 0; done; return 1; }
  tem_j2() { for m in "${MODLIST[@]}"; do [ -s "$m/target/jaguar2.csv" ] && [ "$(wc -l < "$m/target/jaguar2.csv")" -gt 1 ] && return 0; done; return 1; }
  t0=$(date +%s)
  MVN=mvn; EXTRA=()
  echo "1 mvn3.9 javac8 + Jaguar 2" >> "$OUT/tentativas.txt"
  rodar_mvn $MVN
  if falhou && [ -x "$MVN38" ] && grep -q "A required class was missing.*org/codehaus/plexus/util" "$OUT/maven.log"; then
    guarda_log maven_mvn39.log.gz; MVN="$MVN38"
    echo "2 mvn3.8 javac8 (plexus-utils ausente no Maven 3.9)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN
  fi
  if falhou && [ -x "$J7/bin/javac" ] && grep -q "COMPILATION ERROR" "$OUT/maven.log"; then
    guarda_log maven_javac8.log.gz; EXTRA=(-Dmaven.compiler.fork=true -Dmaven.compiler.executable="$J7/bin/javac")
    echo "3 $MVN + javac7 (erro de compilação no javac 8)" >> "$OUT/tentativas.txt"
    rodar_mvn $MVN "${EXTRA[@]}"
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
    guarda "$m/target/jaguar2.csv" "$OUT/jaguar2/jaguar2$suf.csv"
    guarda "$m/target/jaguar2.xml" "$OUT/jaguar2/jaguar2$suf.xml"
    guarda "$m/target/jacoco.exec" "$OUT/jaguar2/jacoco$suf.exec"
    for x in "$m"/target/jaguar2-run-*.csv "$m"/target/jaguar2-run-*.xml; do   # saída de cada rodada do Surefire
      [ -f "$x" ] && guarda "$x" "$OUT/jaguar2/$(basename "$x")"
    done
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
    # testes: as classes que o Surefire executou neste módulo; sem relatório, *Test.class
    lst="$MD/target/jaguar1-tests.txt"
    if ls "$MD"/target/surefire-reports/TEST-*.xml >/dev/null 2>&1; then
      ls "$MD"/target/surefire-reports/TEST-*.xml | sed 's#.*/TEST-##; s#\.xml$##' | sort -u > "$lst"
    else
      (cd "$MD/target/test-classes" && find . -name '*Test.class' ! -name '*$*' | sed 's#^\./##; s#\.class$##; s#/#.#g') > "$lst"
    fi
    cp "$lst" "$OUT/jaguar1/testes$i.txt"
    dep=""; [ -f "$MD/target/jaguar-cp.txt" ] && dep=$(tr ':' '\n' < "$MD/target/jaguar-cp.txt" | grep -v -E '/br/usp/each/saeg/jaguar2|/org/jacoco/' | paste -sd:)
    sib=$(find "$WT" -path '*/target/classes' -type d ! -path "$MD/target/classes" 2>/dev/null | paste -sd:)
    CP="$MD/target/classes:$MD/target/test-classes:$JAG1:$AG1:$dep:$sib"
    echo "$CP" | tr ':' '\n' > "$OUT/jaguar1/classpath$i.txt"
    echo "java -Djaguar.port=$PORTA -javaagent:$AG1=output=tcpserver,port=$PORTA -cp <classpath$i.txt> br.usp.each.saeg.jaguar.core.cli.JaguarRunner --outputType F --output control-flow-$i --logLevel INFO --projectDir $MD --classesDir $MD/target/classes --testsDir $MD/target/test-classes --testsListFile $lst" > "$OUT/jaguar1/comando$i.txt"
    ( cd "$MD" && timeout "$J1_TIMEOUT_S" "${RUNAS[@]}" java -Djaguar.port="$PORTA" -javaagent:"$AG1"=output=tcpserver,port="$PORTA" \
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

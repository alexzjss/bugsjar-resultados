#!/usr/bin/env bash
# Roda `mvn test` em UM bug do Bugs.jar num ambiente Linux (sessão de nuvem do Claude).
# Uso: rodar_bug.sh <lote> <projeto> <bug> <modulos>
#   <modulos>: "." = raiz; senão lista separada por vírgula (vira -pl ... -am).
# Saída completa em $REPO/resultados/nuvem/<lote>/<projeto>/<bug>/ e uma linha em resultados.csv do lote.
set -u
LOTE="$1"; P="$2"; B="$3"; MODS="${4:-.}"
REPO="${REPO:-$(cd "$(dirname "$0")/../.." && pwd)}"
WORK="${WORK:-/tmp/w}"
M2="${M2:-/tmp/m2}"
TIMEOUT_S="${TIMEOUT_S:-1500}"
OUT="$REPO/resultados/nuvem/$LOTE/$P/$B"
CSV="$REPO/resultados/nuvem/$LOTE/resultados.csv"
WT="$WORK/$B"
# usa o JDK 8 se estiver instalado
if [ -d /usr/lib/jvm/java-8-openjdk-amd64 ]; then export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64; export PATH="$JAVA_HOME/bin:$PATH"; fi

mkdir -p "$OUT"
[ -f "$OUT/result.json" ] && exit 0            # já feito (retomável)
mkdir "$OUT/.claim" 2>/dev/null || exit 0       # reserva atômica

inicio=$(date +%s)
rm -rf "$WT"
if ! git clone -q --depth 1 --branch "$B" "https://github.com/bugs-dot-jar/$P.git" "$WT" >"$OUT/checkout.log" 2>&1; then
  st=checkout_falhou
else
  cd "$WT"
  . "$REPO/ferramentas/nuvem/ajustes_bug.sh"   # AJ_FLAGS (ex.: jackrabbit.version publicada no oak)
  [ -f .bugs-dot-jar/test-results.txt ] && gzip -c .bugs-dot-jar/test-results.txt > "$OUT/ref_test-results.txt.gz"
  [ -f .bugs-dot-jar/developer-patch.diff ] && cp .bugs-dot-jar/developer-patch.diff "$OUT/"
  ESC=()
  if [ "$MODS" != "." ]; then ESC=(-pl "$MODS" -am -DfailIfNoTests=false -Dsurefire.failIfNoSpecifiedTests=false); fi
  # wicket 1.2/1.3 (WICKET-16, -208): não há pom.xml na raiz; o módulo "wicket/" tem o próprio pom (pai por relativePath ../wicket-parent).
  # Roda o Maven de dentro do módulo, sem -pl/-am.
  if [ "$MODS" != "." ] && [ ! -f pom.xml ] && [ -f "$MODS/pom.xml" ]; then
    cd "$MODS"; ESC=(-DfailIfNoTests=false); echo "sem pom na raiz: Maven roda dentro de $MODS" >> "$OUT/alteracoes.txt"
  fi
  export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Duser.language=en -Duser.country=US"
  export MAVEN_OPTS="${MAVEN_OPTS:--Xmx2g}"
  t0=$(date +%s)
  # settings.xml da nuvem: desliga o bloqueio de repositórios http do Maven 3.9 e manda os snapshots da Apache
  # (declarados como http:// nos poms antigos) para https://repository.apache.org/snapshots
  SETTINGS="$REPO/ferramentas/nuvem/settings_nuvem.xml"
  J7="${J7:-/opt/jdk7/usr/lib/jvm/java-7-openjdk-amd64}"
  # BUILD_USER=<usuário>: roda o Maven como usuário comum. Como root, testes que dependem de permissão de arquivo
  # (ex.: flink TaskManagerStartupTest.testIODirectoryNotWritable) não falham como esperado e travam até o timeout.
  RUNAS=()
  : > "$OUT/tentativas.txt"
  if [ -n "${BUILD_USER:-}" ] && [ "$(id -u)" = 0 ] && id "$BUILD_USER" >/dev/null 2>&1; then
    M2="${M2}_${BUILD_USER}"; mkdir -p "$M2"; chown "$BUILD_USER" "$M2"
    chown -R "$BUILD_USER" "$WT"
    RUNAS=(runuser -u "$BUILD_USER" -- env HOME="$(getent passwd "$BUILD_USER" | cut -d: -f6)" PATH="$PATH" \
           JAVA_HOME="${JAVA_HOME:-}" JAVA_TOOL_OPTIONS="$JAVA_TOOL_OPTIONS" MAVEN_OPTS="$MAVEN_OPTS")
    echo "0 Maven como o usuário $BUILD_USER (não root)" > "$OUT/tentativas.txt"
  fi
  rodar_mvn() {  # rodar_mvn <mvn> [args extras...]
    local m="$1"; shift
    timeout "$TIMEOUT_S" "${RUNAS[@]}" "$m" -B -V -s "$SETTINGS" -Dmaven.repo.local="$M2" -Dmaven.test.failure.ignore=true \
      -Drat.skip=true -Drat.ignoreErrors=true -Drat.numUnapprovedLicenses=100000 -Denforcer.skip=true -Dcheckstyle.skip=true -Dlicense.skip=true \
      -Dmaven.javadoc.skip=true -Danimal.sniffer.skip=true -Dfindbugs.skip=true -Dpmd.skip=true -Djacoco.skip=true -Dclirr.skip=true -Dmaven.yuicompressor.skip=true \
      "${AJ_FLAGS[@]}" "$@" "${ESC[@]}" test > "$OUT/maven.log" 2>&1
    rc=$?
    # o timeout só mata o mvn; as JVMs forkadas do Surefire ficariam órfãs consumindo RAM
    pkill -9 -f "$WT/" 2>/dev/null; sleep 1
  }
  falhou() { [ $rc -ne 124 ] && ! grep -q "BUILD SUCCESS" "$OUT/maven.log"; }
  echo "1 mvn3.9 javac8" >> "$OUT/tentativas.txt"
  rodar_mvn mvn
  # plugins antigos (ex.: yuicompressor 1.4.0 no wicket 6/7) dependem do plexus-utils que o Maven 3.9 não injeta
  # mais; nesse caso repete com o Maven 3.8 (MVN38), guardando o log da 1a tentativa em maven_mvn39.log.gz
  MVN38="${MVN38:-/opt/mvn38/apache-maven-3.8.8/bin/mvn}"
  MVN=mvn
  if falhou && [ -x "$MVN38" ] && grep -q "A required class was missing.*org/codehaus/plexus/util" "$OUT/maven.log"; then
    gzip -c "$OUT/maven.log" > "$OUT/maven_mvn39.log.gz"; MVN="$MVN38"
    echo "2 mvn3.8 javac8 (plexus-utils ausente no Maven 3.9)" >> "$OUT/tentativas.txt"
    rodar_mvn "$MVN"
  fi
  # código antigo (wicket 1.x, camel 1.x/2.x) que o javac 8 rejeita (inferência de genéricos): compila com o
  # javac do JDK 7 (fork) e roda os testes no JDK 8, como a referência. Log da tentativa anterior em maven_javac8.log.gz
  if falhou && [ -x "$J7/bin/javac" ] && grep -qE "COMPILATION ERROR|Compilation failure" "$OUT/maven.log"; then
    gzip -c "$OUT/maven.log" > "$OUT/maven_javac8.log.gz"
    echo "3 $MVN + javac7 (erro de compilação no javac 8)" >> "$OUT/tentativas.txt"
    LC_ALL=C.UTF-8 rodar_mvn "$MVN" -Dmaven.compiler.fork=true -Dmaven.compiler.executable="$J7/bin/javac" -Dmaven.compiler.source=1.5 -Dmaven.compiler.target=1.5
  fi
  mvn_s=$(( $(date +%s) - t0 ))
  if [ $rc -eq 124 ]; then st=timeout
  elif grep -q "BUILD SUCCESS" "$OUT/maven.log"; then st=ok
  else st=falha_build; fi
  # um teste por linha, a partir dos XML do Surefire (modulo, classe, metodo, P/F/E/S, tempo)
  find . -path '*/target/surefire-reports/TEST-*.xml' -print0 2>/dev/null | \
    xargs -0 -r python3 "$REPO/ferramentas/nuvem/surefire_tsv.py" > "$OUT/tests.tsv" 2>/dev/null
  # guarda os relatórios do Surefire completos
  find . -path '*/target/surefire-reports/*' -type f -print0 2>/dev/null | tar --null -czf "$OUT/surefire-reports.tar.gz" -T - 2>/dev/null
  [ "$st" = ok ] && [ ! -s "$OUT/tests.tsv" ] && st=sem_testes
fi
fim=$(date +%s)
segundos=$(( fim - inicio ))

python3 "$REPO/ferramentas/nuvem/resumo_bug.py" "$OUT" "$P" "$B" "$MODS" "$st" "${rc:-}" "$segundos" "${mvn_s:-}" "$CSV"
[ -f "$OUT/maven.log" ] && gzip -f "$OUT/maven.log"
rmdir "$OUT/.claim" 2>/dev/null
cd / && rm -rf "$WT"
exit 0

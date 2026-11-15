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
  [ -f .bugs-dot-jar/test-results.txt ] && gzip -c .bugs-dot-jar/test-results.txt > "$OUT/ref_test-results.txt.gz"
  [ -f .bugs-dot-jar/developer-patch.diff ] && cp .bugs-dot-jar/developer-patch.diff "$OUT/"
  ESC=()
  if [ "$MODS" != "." ]; then ESC=(-pl "$MODS" -am -DfailIfNoTests=false -Dsurefire.failIfNoSpecifiedTests=false); fi
  export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Duser.language=en -Duser.country=US"
  export MAVEN_OPTS="${MAVEN_OPTS:--Xmx2g}"
  t0=$(date +%s)
  timeout "$TIMEOUT_S" mvn -B -V -Dmaven.repo.local="$M2" -Dmaven.test.failure.ignore=true \
    -Drat.skip=true -Drat.ignoreErrors=true -Drat.numUnapprovedLicenses=100000 -Denforcer.skip=true -Dcheckstyle.skip=true -Dlicense.skip=true \
    -Dmaven.javadoc.skip=true -Danimal.sniffer.skip=true -Dfindbugs.skip=true -Dpmd.skip=true -Dclirr.skip=true -Dmaven.yuicompressor.skip=true \
    "${ESC[@]}" test > "$OUT/maven.log" 2>&1
  rc=$?
  # o timeout só mata o mvn; as JVMs forkadas do Surefire ficariam órfãs consumindo RAM
  pkill -9 -f "$WT/" 2>/dev/null; sleep 1
  # plugins antigos (ex.: yuicompressor 1.4.0 no wicket 6/7) dependem do plexus-utils que o Maven 3.9 não injeta
  # mais; nesse caso repete com o Maven 3.8 (MVN38), guardando o log da 1a tentativa em maven_mvn39.log.gz
  MVN38="${MVN38:-/opt/mvn38/apache-maven-3.8.8/bin/mvn}"
  if [ $rc -ne 124 ] && [ -x "$MVN38" ] && ! grep -q "BUILD SUCCESS" "$OUT/maven.log" && \
     grep -q "A required class was missing.*org/codehaus/plexus/util" "$OUT/maven.log"; then
    gzip -c "$OUT/maven.log" > "$OUT/maven_mvn39.log.gz"
    timeout "$TIMEOUT_S" "$MVN38" -B -V -Dmaven.repo.local="$M2" -Dmaven.test.failure.ignore=true \
      -Drat.skip=true -Drat.ignoreErrors=true -Drat.numUnapprovedLicenses=100000 -Denforcer.skip=true -Dcheckstyle.skip=true -Dlicense.skip=true \
      -Dmaven.javadoc.skip=true -Danimal.sniffer.skip=true -Dfindbugs.skip=true -Dpmd.skip=true -Dclirr.skip=true -Dmaven.yuicompressor.skip=true \
      "${ESC[@]}" test > "$OUT/maven.log" 2>&1
    rc=$?
    pkill -9 -f "$WT/" 2>/dev/null; sleep 1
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

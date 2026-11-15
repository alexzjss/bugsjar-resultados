#!/usr/bin/env bash
# Roda `mvn test` puro em UM bug, num worktree isolado. Uso: run_one_maven.sh <projeto> <bug>
# Saidas: E:/bugsjar-maven-puro/<projeto>/<bug>/{maven.log,checkout.log,summary.txt}
set -u
P="$1"; B="$2"
ROOT=/e/Documentos/GitHub/bugs-dot-jar
BASE=/e/bugsjar-maven-puro
OUT="$BASE/$P/$B"
WT="$BASE/_wt/$P/$B"
mkdir -p "$OUT"
if [ -f "$OUT/summary.txt" ]; then exit 0; fi
# reserva atomica: so um rodador pega cada bug
mkdir "$OUT/.claim" 2>/dev/null || exit 0

rm -rf "$WT"; git -C "$ROOT/$P" worktree prune >/dev/null 2>&1
if ! git -C "$ROOT/$P" worktree add --detach "$WT" "origin/$B" >"$OUT/checkout.log" 2>&1; then
  echo "status=checkout_falhou" > "$OUT/summary.txt"
  exit 0
fi

cd "$WT" || exit 0
start=$(date +%s)
timeout "${MVN_TIMEOUT:-1500}" mvn -B test -fae -Dmaven.test.failure.ignore=true > "$OUT/maven.log" 2>&1
rc=$?
secs=$(( $(date +%s) - start ))

if [ $rc -eq 124 ]; then st=timeout
elif grep -q "BUILD SUCCESS" "$OUT/maven.log"; then st=BUILD_SUCCESS
elif grep -q "BUILD FAILURE" "$OUT/maven.log"; then st=BUILD_FAILURE
else st=desconhecido; fi
tests=$(grep -E '^\[(INFO|WARNING|ERROR)\] Tests run:' "$OUT/maven.log" | tail -1 | sed 's/^\[[A-Z]*\] //')

echo "status=$st;rc=$rc;segundos=$secs;testes=$tests" > "$OUT/summary.txt"

cd "$ROOT/$P" || exit 0
git -C "$ROOT/$P" worktree remove --force "$WT" >>"$OUT/checkout.log" 2>&1
exit 0

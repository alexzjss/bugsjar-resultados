#!/usr/bin/env bash
# Roda um lote de bugs em paralelo e salva (commit + push) os resultados periodicamente.
# Uso: rodar_lote.sh <lote> [workers]
#   lê lotes/<lote>.txt (linhas "projeto bug modulos"; '#' = comentário)
#   grava em resultados/nuvem/<lote>/ e faz push na branch atual a cada SALVAR_S segundos.
# Retomável: bugs com result.json já existente são pulados.
# BUG_SCRIPT=rodar_bug_jaguar.sh RESUMO_SCRIPT=resumo_lote_jaguar.py: rodada Jaguar 1 + Jaguar 2 (padrão: Maven puro).
set -u
LOTE="$1"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
LISTA="$REPO/lotes/$LOTE.txt"
SAIDA="${SAIDA:-$LOTE}"   # pasta de saída (padrão = lote; rodadas Jaguar/fork usam outra para não colidir com o Maven)
DIR="$REPO/resultados/nuvem/$SAIDA"
SALVAR_S="${SALVAR_S:-600}"
BUG_SCRIPT="${BUG_SCRIPT:-rodar_bug.sh}"
RESUMO_SCRIPT="${RESUMO_SCRIPT:-resumo_lote.py}"
export BUG_SCRIPT
[ -f "$LISTA" ] || { echo "lista não encontrada: $LISTA"; exit 1; }
mkdir -p "$DIR"

if [ -n "${2:-}" ]; then W="$2"; else
  cpus=$(nproc); ram=$(free -g | awk '/Mem:/{print $7}')
  W=$cpus; [ $(( ram / 3 )) -lt "$W" ] && W=$(( ram / 3 )); [ "$W" -lt 1 ] && W=1
fi

{
  echo "inicio=$(date -Is)"; echo "workers=$W"; echo "nproc=$(nproc)"; free -g | sed -n 2p
  java -version 2>&1 | head -1; mvn -v 2>&1 | head -1
} > "$DIR/ambiente.txt"

salvar() {
  ( flock 9
    cd "$REPO"
    git add -A "resultados/nuvem/$SAIDA" >/dev/null 2>&1
    git commit -q -m "nuvem/$LOTE: $(ls "$DIR"/*/*/result.json 2>/dev/null | wc -l) bugs concluídos" >/dev/null 2>&1 || true
    git push -q origin HEAD >/dev/null 2>&1 || echo "$(date -Is) push falhou" >> "$DIR/push_falhas.log"
  ) 9>"/tmp/salvar_$LOTE.lock"
}

( while sleep "$SALVAR_S"; do salvar; done ) &
SALVADOR=$!

grep -vE '^\s*(#|$)' "$LISTA" | \
  xargs -P "$W" -L 1 bash -c 'bash "$0/ferramentas/nuvem/$BUG_SCRIPT" "$1" "$2" "$3" "${4:-.}"' "$REPO" "$LOTE"

kill "$SALVADOR" 2>/dev/null
echo "fim=$(date -Is)" >> "$DIR/ambiente.txt"
python3 "$REPO/ferramentas/nuvem/$RESUMO_SCRIPT" "$DIR" > "$DIR/RESUMO.md"
salvar
echo "lote $LOTE concluído: $(ls "$DIR"/*/*/result.json | wc -l) bugs"

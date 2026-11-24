#!/usr/bin/env bash
# Roda um lote da rodada "j2fork" (fork c3nt4ur1 do Jaguar 2, matriz de cobertura). Uso: rodar_lote_j2fork.sh <lote> [workers=3]
# É o rodar_lote.sh com o script por bug do fork e o Maven como usuário `builder` (preparar_jaguar.sh).
# Retomável: bugs com result.json são pulados. Faz commit + push na branch atual a cada 10 min.
export BUG_SCRIPT=rodar_bug_j2fork.sh RESUMO_SCRIPT=resumo_lote_j2fork.py BUILD_USER="${BUILD_USER:-builder}"
export TIMEOUT_S="${TIMEOUT_S:-18000}"
exec bash "$(dirname "$0")/rodar_lote.sh" "$1" "${2:-3}"

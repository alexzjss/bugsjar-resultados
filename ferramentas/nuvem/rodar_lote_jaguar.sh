#!/usr/bin/env bash
# Roda um lote da rodada Jaguar (Jaguar 2 + Jaguar 1). Uso: rodar_lote_jaguar.sh <lote> [workers=3]
# É o rodar_lote.sh com o script por bug do Jaguar e o Maven/Jaguar 1 como usuário `builder` (preparar_jaguar.sh).
# Retomável: bugs com result.json são pulados. Faz commit + push na branch atual a cada 10 min.
export BUG_SCRIPT=rodar_bug_jaguar.sh RESUMO_SCRIPT=resumo_lote_jaguar.py BUILD_USER="${BUILD_USER:-builder}"
export TIMEOUT_S="${TIMEOUT_S:-3600}" J1_TIMEOUT_S="${J1_TIMEOUT_S:-10800}"
exec bash "$(dirname "$0")/rodar_lote.sh" "$1" "${2:-3}"

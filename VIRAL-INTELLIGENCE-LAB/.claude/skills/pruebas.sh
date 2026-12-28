#!/usr/bin/env bash
# Corre en paralelo las pruebas de todas las skills. Uso: .claude/skills/pruebas.sh [python]
cd "$(dirname "$0")" || exit 1; PY=${1:-python3}; T=$(mktemp -d); F=0; declare -A P
for d in */tests; do s=${d%/tests}; "$PY" -m unittest discover -s "$d" -p 'test_*.py' >"$T/$s" 2>&1 & P[$s]=$!; done
for s in "${!P[@]}"; do if wait "${P[$s]}"; then echo "OK    $s ($(grep -oE 'Ran [0-9]+' "$T/$s"))"; else echo "FALLA $s"; cat "$T/$s"; F=1; fi; done; rm -rf "$T"; exit $F

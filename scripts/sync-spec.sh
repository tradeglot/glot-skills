#!/usr/bin/env bash
# Refresh vendor/glot-spec from a glot-spec checkout. Usage: scripts/sync-spec.sh ../glot-spec
set -euo pipefail
src=${1:?path to a glot-spec checkout}
cp "$src/spec/grammar.ebnf" "$src/scripts/check_grammar.py" vendor/glot-spec/
echo "glot-spec $(git -C "$src" rev-parse --short HEAD) ($(git -C "$src" rev-parse --abbrev-ref HEAD))" > vendor/glot-spec/VERSION
cat vendor/glot-spec/VERSION

#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
sh scripts/gates/shell_lint.sh
bash scripts/gates/format.sh
command -v python3 >/dev/null || {
    echo "gates: python3 missing" >&2
    exit 2
}
if command -v ruff >/dev/null 2>&1; then
    RUFF=(ruff)
elif command -v uvx >/dev/null 2>&1; then
    RUFF=(uvx --from ruff==0.17.6 ruff)
else
    echo "gates: ruff missing (install ruff==0.17.6 or uv)" >&2
    exit 2
fi
if command -v ty >/dev/null 2>&1; then
    TY=(ty)
elif command -v uvx >/dev/null 2>&1; then
    TY=(uvx --from ty==0.0.110 ty)
else
    echo "gates: ty missing (install ty==0.0.110 or uv)" >&2
    exit 2
fi
"${RUFF[@]}" format --check .
"${RUFF[@]}" check .
"${TY[@]}" check .
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py'

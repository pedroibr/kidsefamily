#!/bin/sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
VERSION_DIR=$(dirname "$SCRIPT_DIR")
python3 "$SCRIPT_DIR/gerar_especificacao.py"
capcut compile "$VERSION_DIR/especificacao-capcut.json" --check

#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd -- "$(dirname -- "$0")" && pwd)
mkdir -p "$ROOT/.local-tool/bin"
command -v python3 >/dev/null
if [[ ! -x "$ROOT/.local-tool/bin/uv" ]]; then
 curl -4 -fL https://github.com/astral-sh/uv/releases/download/0.8.17/uv-x86_64-unknown-linux-gnu.tar.gz -o "$ROOT/.local-tool/uv.tar.gz"
 tar -xzf "$ROOT/.local-tool/uv.tar.gz" -C "$ROOT/.local-tool"
 ln -sf ../uv-x86_64-unknown-linux-gnu/uv "$ROOT/.local-tool/bin/uv"
fi
"$ROOT/.local-tool/bin/uv" --version

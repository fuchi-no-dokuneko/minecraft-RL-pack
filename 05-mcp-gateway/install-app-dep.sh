#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
"$APP/install-local-app-build.sh"
bash "$ROOT/03-control-platform/install-proxy.sh"
export UV_CACHE_DIR="$ROOT/.local-tool/uv-cache"
"$ROOT/.local-tool/bin/uv" pip install --python "$APP/.local-tool-app/venv/bin/python" -e "$ROOT/01-contracts-sdk" -e "$APP" pytest==8.4.1

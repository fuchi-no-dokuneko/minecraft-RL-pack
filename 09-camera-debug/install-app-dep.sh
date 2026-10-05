#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export UV_CACHE_DIR="$ROOT/.local-tool/uv-cache"
"$ROOT/.local-tool/bin/uv" pip install --python "$ROOT/03-control-platform/.local-tool-app/venv/bin/python" -e "$APP"
"$APP/build.sh" build --offline
mkdir -p "$ROOT/06-camera-runtime/.local-tool-app/runtime-uat/mods"
ln -sfn "$APP/build/libs/camera-debug-dev.jar" "$ROOT/06-camera-runtime/.local-tool-app/runtime-uat/mods/camera-debug-dev.jar"

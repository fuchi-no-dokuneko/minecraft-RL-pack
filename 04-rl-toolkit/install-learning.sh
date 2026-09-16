#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export UV_CACHE_DIR="$ROOT/.local-tool/uv-cache"
"$ROOT/.local-tool/bin/uv" pip install --python "$APP/.local-tool-app/venv/bin/python" \
 torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
"$ROOT/.local-tool/bin/uv" pip install --python "$APP/.local-tool-app/venv/bin/python" stable-baselines3==2.7.0

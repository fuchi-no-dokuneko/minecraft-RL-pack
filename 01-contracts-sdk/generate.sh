#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export UV_CACHE_DIR="$ROOT/.local-tool/uv-cache"
"$APP/.local-tool-app/venv/bin/python" "$APP/protocol_manifest.py"
"$ROOT/.local-tool/bin/uv" pip install --python "$APP/.local-tool-app/venv/bin/python" grpcio-tools==1.68.1
mkdir -p "$APP/.local-tool-app/generated"
"$APP/.local-tool-app/venv/bin/python" -m grpc_tools.protoc \
 -I "$APP/src/main/proto" --python_out="$APP/.local-tool-app/generated" \
 --grpc_python_out="$APP/.local-tool-app/generated" "$APP/src/main/proto/mcwire/world.proto"

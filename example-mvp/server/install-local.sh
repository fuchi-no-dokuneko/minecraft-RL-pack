#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export UV_CACHE_DIR="$PWD/.local-tool/uv-cache"
export UV_PROJECT_ENVIRONMENT="$PWD/server/.local-tool-app/venv"
export UV_PYTHON_DOWNLOADS=never
.local-tool/bin/uv sync --locked --python /usr/bin/python3 "${@}"
mkdir -p server/.local-tool-app/generated
server/.local-tool-app/venv/bin/python -m grpc_tools.protoc -I protocol \
  --python_out=server/.local-tool-app/generated \
  --grpc_python_out=server/.local-tool-app/generated protocol/world.proto

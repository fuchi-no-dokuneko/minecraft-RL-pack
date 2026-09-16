#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
"$ROOT/install-local-build.sh"
"$ROOT/.local-tool/bin/uv" venv --allow-existing --python python3 "$APP/.local-tool-app/venv"

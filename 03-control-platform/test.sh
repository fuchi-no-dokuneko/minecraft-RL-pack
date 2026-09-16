#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export PYTHONPATH="$ROOT/01-contracts-sdk/.local-tool-app/generated"
exec "$APP/.local-tool-app/venv/bin/python" -m pytest "$ROOT/01-contracts-sdk/src/test" "$APP/src/test" "$@"

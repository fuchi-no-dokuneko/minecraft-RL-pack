#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export PYTHONPATH="$ROOT/01-contracts-sdk/.local-tool-app/generated${PYTHONPATH:+:$PYTHONPATH}"
exec "$APP/.local-tool-app/venv/bin/python" -m mc_contracts.process "$APP" mc_platform.service --preserve-detached "$@"

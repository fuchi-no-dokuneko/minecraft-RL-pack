#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
exec "$APP/.local-tool-app/venv/bin/python" -m mc_contracts.process "$APP" mc_rl.train_service --context train "$@"

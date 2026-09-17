#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
exec "$APP/.local-tool-app/venv/bin/python" -m mc_contracts.process "$APP" mc_camera.launch --context uat "$@"

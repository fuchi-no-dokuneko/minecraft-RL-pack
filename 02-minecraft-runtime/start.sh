#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
exec "$ROOT/03-control-platform/.local-tool-app/venv/bin/python" -m mc_platform.instance_cli "$ROOT" "$@"

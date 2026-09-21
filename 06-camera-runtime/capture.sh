#!/usr/bin/env bash
set -euo pipefail
app="$(cd -- "$(dirname -- "$0")" && pwd)"
exec "$app/.local-tool-app/venv/bin/python" "$app/src/test/native_capture.py" "$@"

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ " $* " != *" --offline "* ]]; then
  ../run-python tools/prime-npm-cache.py
fi
exec ./.local-tool-app/install-local.sh --offline "$@"

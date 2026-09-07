#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
exec ./.local-tool-app/install-local.sh "$@"

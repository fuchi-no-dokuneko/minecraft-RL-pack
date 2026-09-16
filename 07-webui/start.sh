#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
exec "$(dirname "$APP")/03-control-platform/start.sh" "$@"

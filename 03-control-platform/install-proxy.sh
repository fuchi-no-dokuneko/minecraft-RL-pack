#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
TOOLS="$ROOT/.local-tool/nginx"
mkdir -p "$TOOLS"
if [[ ! -x "$TOOLS/usr/sbin/nginx" ]]; then
 cd "$TOOLS"
 apt-get -o Acquire::ForceIPv4=true download nginx=1.24.0-2ubuntu7.18
 for package in nginx_*.deb; do dpkg-deb -x "$package" "$TOOLS"; done
fi
"$TOOLS/usr/sbin/nginx" -v

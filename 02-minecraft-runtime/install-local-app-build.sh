#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
"$ROOT/install-local-build.sh"
if [[ ! -x "$ROOT/.local-tool/jdk/bin/java" ]]; then
 curl -4 -fL 'https://api.adoptium.net/v3/binary/version/jdk-21.0.8%2B9/linux/x64/jdk/hotspot/normal/eclipse' -o "$ROOT/.local-tool/jdk.tar.gz"
 mkdir -p "$ROOT/.local-tool/jdk"
 tar -xzf "$ROOT/.local-tool/jdk.tar.gz" --strip-components=1 -C "$ROOT/.local-tool/jdk"
fi

#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
"$APP/install-local-app-build.sh"
mkdir -p "$APP/.local-tool-app"
if [[ ! -f "$APP/.local-tool-app/fabric-server.jar" ]]; then
 curl -4 -fL https://meta.fabricmc.net/v2/versions/loader/1.21.1/0.16.14/1.0.3/server/jar -o "$APP/.local-tool-app/fabric-server.jar"
fi
if [[ ! -f "$APP/.local-tool-app/fabric-api.jar" ]]; then
 curl -4 -fL 'https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/0.116.17+1.21.1/fabric-api-0.116.17+1.21.1.jar' -o "$APP/.local-tool-app/fabric-api.jar"
fi
"$APP/build.sh" build

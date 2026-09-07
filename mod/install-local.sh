#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .local-tool-app
curl -4 -fL --max-time 180 \
  https://meta.fabricmc.net/v2/versions/loader/1.21.1/0.16.14/1.0.3/server/jar \
  -o .local-tool-app/fabric-server.jar
curl -4 -fL --max-time 180 \
  https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/0.116.17+1.21.1/fabric-api-0.116.17+1.21.1.jar \
  -o .local-tool-app/fabric-api.jar

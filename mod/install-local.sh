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
curl -4 -fL --max-time 180 \
  https://cdn.modrinth.com/data/1u6JkXh5/versions/WTAFvuRx/worldedit-mod-7.3.8.jar \
  -o .local-tool-app/worldedit.jar
printf '%s  %s\n' 5e7752c97876d87411e3760bcc573cc431f43c453722e6959fa7fe54db1b01ca .local-tool-app/worldedit.jar | sha256sum -c -
cd ..
python3 tools/audit-worldedit.py

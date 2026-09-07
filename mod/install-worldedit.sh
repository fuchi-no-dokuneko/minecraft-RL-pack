#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
curl -4 -fLsS --max-time 180 \
  https://cdn.modrinth.com/data/1u6JkXh5/versions/WTAFvuRx/worldedit-mod-7.3.8.jar \
  -o mod/.local-tool-app/worldedit.jar
python3 tools/audit-worldedit.py

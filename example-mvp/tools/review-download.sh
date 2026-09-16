#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p mod/.local-tool-app/review client-observer/.local-tool-app/review
curl -4 -fLsS --max-time 180 \
  https://codeload.github.com/EngineHub/WorldEdit/tar.gz/7d32b456e7c3237a70e19cca129e51b790c33b73 \
  -o mod/.local-tool-app/review/worldedit.tar.gz
python3 tools/review-extract.py
python3 tools/fetch-craftground-sources.py

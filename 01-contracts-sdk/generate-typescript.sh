#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
source "$NVM_DIR/nvm.sh"
nvm use 24 >/dev/null
cd "$APP"
export NODE_OPTIONS=--dns-result-order=ipv4first
npm install --cache "$ROOT/.local-tool/npm-cache" --no-audit --no-fund
mkdir -p "$APP/.local-tool-app/generated-typescript"
"$APP/.local-tool-app/venv/bin/python" -m grpc_tools.protoc  -I "$APP/src/main/proto" --plugin=protoc-gen-ts_proto="$APP/node_modules/.bin/protoc-gen-ts_proto"  --ts_proto_out="$APP/.local-tool-app/generated-typescript"  --ts_proto_opt=esModuleInterop=true,outputServices=generic-definitions,snakeToCamel=false  "$APP/src/main/proto/mcwire/world.proto"

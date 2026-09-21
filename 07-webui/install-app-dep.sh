#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
source "$APP/install-local-app-build.sh"
"$(dirname "$APP")/01-contracts-sdk/generate-typescript.sh"
cd "$APP"
export NODE_OPTIONS=--dns-result-order=ipv4first
npm install --cache "$(dirname "$APP")/.local-tool/npm-cache" --no-audit --no-fund
npm run build

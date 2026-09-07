#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export npm_config_cache="$PWD/npm-cache"
export NODE_OPTIONS=--dns-result-order=ipv4first
npm install --ignore-scripts --no-audit --no-fund --save-exact \
  playwright@1.55.0 three@0.180.0

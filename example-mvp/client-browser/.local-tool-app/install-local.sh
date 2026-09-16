#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export npm_config_cache="${npm_config_cache:-$PWD/npm-cache}"
export NODE_OPTIONS=--dns-result-order=ipv4first
cp ../package.json ../package-lock.json .
npm ci --ignore-scripts --no-audit --no-fund "${@}"

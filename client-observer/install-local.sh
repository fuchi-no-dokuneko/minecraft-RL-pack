#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
./client-observer/build-native.sh
./run-python client-observer/prepare-packs.py

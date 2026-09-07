#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p client-observer/.local-tool-app/capture
exec ./run-python client-observer/launch.py

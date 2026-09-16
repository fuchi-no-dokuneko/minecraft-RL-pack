#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
[[ -s "$NVM_DIR/nvm.sh" ]] || { echo 'nvm is required'; exit 1; }
source "$NVM_DIR/nvm.sh"
nvm use 24 >/dev/null
node --version

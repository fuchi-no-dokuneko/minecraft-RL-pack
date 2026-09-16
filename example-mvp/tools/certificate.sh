#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dir=server/.local-tool-app/tls
mkdir -p "$dir"
if ! test -s "$dir/server.key" || ! test -s "$dir/server.pem"; then
  openssl req -x509 -newkey rsa:2048 -sha256 -nodes -days 365 \
    -keyout "$dir/server.key" -out "$dir/server.pem" \
    -subj '/CN=minecraft-rl.local' \
    -addext 'subjectAltName=DNS:localhost,DNS:minecraft-rl.local,IP:127.0.0.1'
  chmod 600 "$dir/server.key"
fi

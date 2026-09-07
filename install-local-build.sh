#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .local-tool/downloads .local-tool/bin
fetch() { curl -4 -fLsS --connect-timeout 20 --max-time 600 "$1" -o "$2"; }
if ! test -x .local-tool/bin/uv; then
  fetch https://github.com/astral-sh/uv/releases/download/0.8.17/uv-x86_64-unknown-linux-gnu.tar.gz .local-tool/downloads/uv.tar.gz
  tar -xzf .local-tool/downloads/uv.tar.gz -C .local-tool
  ln -sf ../uv-x86_64-unknown-linux-gnu/uv .local-tool/bin/uv
fi
if ! test -x .local-tool/jdk/bin/javac; then
  fetch 'https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.8%2B9/OpenJDK21U-jdk_x64_linux_hotspot_21.0.8_9.tar.gz' .local-tool/downloads/jdk.tar.gz
  mkdir -p .local-tool/jdk
  tar -xzf .local-tool/downloads/jdk.tar.gz -C .local-tool/jdk --strip-components=1
fi
if ! test -x .local-tool/gradle-8.12/bin/gradle; then
  fetch https://services.gradle.org/distributions/gradle-8.12-bin.zip .local-tool/downloads/gradle.zip
  unzip -q .local-tool/downloads/gradle.zip -d .local-tool
fi
.local-tool/bin/uv --version
.local-tool/jdk/bin/javac -version

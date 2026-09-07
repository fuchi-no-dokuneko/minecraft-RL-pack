#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p client-observer/.local-tool-app/native
c++ -std=c++17 -O2 -fPIC -shared \
  -I.local-tool/jdk/include -I.local-tool/jdk/include/linux \
  client-observer/src/main/craftground/rgb_capture.cpp \
  client-observer/src/main/craftground/jni.cpp \
  -Wl,-l:libGL.so.1 \
  -o client-observer/.local-tool-app/native/libcraftground-capture.so

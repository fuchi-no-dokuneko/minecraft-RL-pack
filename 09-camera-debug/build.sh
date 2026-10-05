#!/usr/bin/env bash
set -euo pipefail
APP=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname "$APP")
export JAVA_HOME="$ROOT/.local-tool/jdk"
export GRADLE_USER_HOME="$ROOT/.local-tool/gradle-cache"
export JAVA_TOOL_OPTIONS="-Djava.net.preferIPv4Stack=true"
exec "$ROOT/06-camera-runtime/gradlew" -p "$APP" --console=plain -Dfabric.loom.ci=true "${@:-build}"

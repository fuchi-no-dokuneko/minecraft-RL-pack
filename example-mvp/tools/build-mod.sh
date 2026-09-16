#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export JAVA_HOME="$PWD/.local-tool/jdk"
export GRADLE_USER_HOME="$PWD/.local-tool/gradle-cache"
mkdir -p .local-tool/tmp
exec 9>.local-tool/build.lock
flock -n 9 || { echo 'PROJECT_GRADLE_BUSY: finish the active client/build first' >&2; exit 75; }
export JAVA_TOOL_OPTIONS="-Djava.net.preferIPv4Stack=true -Djava.io.tmpdir=$PWD/.local-tool/tmp"
exec ./mod/gradlew -Dfabric.loom.ci=true -p mod --console=plain "$@"

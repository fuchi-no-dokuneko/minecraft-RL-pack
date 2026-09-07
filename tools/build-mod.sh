#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export JAVA_HOME="$PWD/.local-tool/jdk"
export GRADLE_USER_HOME="$PWD/.local-tool/gradle-cache"
mkdir -p .local-tool/tmp
export JAVA_TOOL_OPTIONS="-Djava.net.preferIPv4Stack=true -Djava.io.tmpdir=$PWD/.local-tool/tmp"
exec .local-tool/gradle-8.12/bin/gradle -Dfabric.loom.ci=true -p mod --console=plain "$@"

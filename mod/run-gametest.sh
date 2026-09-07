#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
project_root="$PWD"
run="$project_root/mod/.local-tool-app/gametest"
mkdir -p "$run/mods" "$run/.fabric" "$project_root/evidence/gametest"
cp mod/build/libs/minecraft-rl-0.1.0.jar "$run/mods/minecraft-rl.jar"
cp mod/.local-tool-app/fabric-api.jar "$run/mods/fabric-api.jar"
gametest_jar=$(find "$project_root/.local-tool/gradle-cache/caches/modules-2/files-2.1/net.fabricmc.fabric-api/fabric-gametest-api-v1" -name "*.jar" ! -name "*-sources.jar" -print -quit)
cp "$gametest_jar" "$run/mods/fabric-gametest-api.jar"
ln -sfn "$project_root/mod/.local-tool-app/launcher-cache/libraries" "$run/libraries"
ln -sfn "$project_root/mod/.local-tool-app/launcher-cache/.fabric/server" "$run/.fabric/server"
printf 'eula=true\n' > "$run/eula.txt"
printf 'server-port=25577\nserver-ip=0.0.0.0\nonline-mode=false\n' > "$run/server.properties"
cd "$run"
exec "$project_root/.local-tool/jdk/bin/java" -Xmx900m -Djava.net.preferIPv4Stack=true \
 -Dfabric-api.gametest -Dfabric-api.gametest.report-file="$project_root/evidence/gametest/report.xml" \
 -Drl.reference.output="$project_root/evidence/gametest/reference.json.gz" \
 -jar "$project_root/mod/.local-tool-app/fabric-server.jar" nogui

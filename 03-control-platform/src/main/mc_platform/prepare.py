import json
import shutil
import yaml


def prepare(root, name, port,settings=None):
    from .instance_settings import validate
    settings=validate({},settings)
    app = root / "02-minecraft-runtime"
    run = app / "data" / name
    run.mkdir(parents=True, exist_ok=True)
    tools = app / ".local-tool-app"
    for folder in ["libraries", ".fabric/server"]:
        link = run / folder
        link.parent.mkdir(exist_ok=True)
        target = tools / "launcher-cache" / folder
        if target.exists() and not link.exists():
            link.symlink_to(target, target_is_directory=True)
    (run / "mods").mkdir(exist_ok=True)
    from .runtime_artifact import install
    install(app / "build/libs/minecraft-runtime-dev.jar", run / "mods/runtime.jar")
    shutil.copy2(tools / "fabric-api.jar", run / "mods/fabric-api.jar")
    (run / "eula.txt").write_text("eula=true\n")
    rules = yaml.safe_load((app / "config/content-config/gameplay.yaml").read_text())
    rules.update(yaml.safe_load((app/'config/content-config/world.yaml').read_text()))
    (run / "gameplay.json").write_text(json.dumps(rules))
    layers = [dict(block="minecraft:air", height=122), dict(block="minecraft:bedrock", height=1),
              dict(block="minecraft:stone", height=5)]
    values = {"server-ip": "0.0.0.0", "server-port": port, "online-mode": "false",
        "enforce-secure-profile": "false", "white-list": "false", "level-type": "minecraft:flat",
        "generator-settings": json.dumps(dict(layers=layers, biome="minecraft:plains")),
        "level-seed": 11, "generate-structures": "false", "spawn-protection": 0,
        "max-tick-time": -1, "view-distance": settings['view_distance'], "simulation-distance": settings['simulation_distance'],
        "enable-rcon": "false", "enable-query": "false", "max-players": 4,
        "motd": "Minecraft RL native runtime", "gamemode": "survival"}
    (run / "server.properties").write_text("".join(f"{k}={v}\n" for k,v in values.items()))
    return run

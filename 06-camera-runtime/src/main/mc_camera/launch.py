import os
from pathlib import Path
import subprocess
import sys
import yaml

app = Path(os.environ["MC_APP"])
config = yaml.safe_load((app / "config/content-config/camera.yaml").read_text())
import json
x,y,z = config["position"]
(app / "data/camera.json").write_text(json.dumps(dict(config,x=x,y=y,z=z)))
env = dict(os.environ)
import psutil
for process in psutil.process_iter(["name", "cmdline", "uids"]):
    args = process.info["cmdline"] or []
    if process.info["name"] == "Xwayland" and process.info["uids"].real == os.getuid() and "-auth" in args:
        env.update(DISPLAY=args[1], XAUTHORITY=args[args.index("-auth")+1])
        break
env.pop("WAYLAND_DISPLAY", None)
raise SystemExit(subprocess.call([str(app / "build.sh"), "runClient"], env=env))

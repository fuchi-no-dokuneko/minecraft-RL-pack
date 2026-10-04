import os
from pathlib import Path
import subprocess
import sys
import yaml
from .relay import start

app = Path(os.environ["MC_APP"])
config = yaml.safe_load((app / "config/content-config/camera.yaml").read_text())
startup = yaml.safe_load((app / "config/config.yaml").read_text())
from mc_contracts.endpoint import control
control_url = os.environ.get('MC_CONTROL_URL') or startup.get('control_url') or control()['url']
context = os.environ.get("MC_CONTEXT") or "uat"
data=app/"data"/context
data.mkdir(parents=True,exist_ok=True)
import json
x,y,z = config["position"]
(data / "camera.json").write_text(json.dumps(dict(config,x=x,y=y,z=z)))
runtime=app/".local-tool-app"/f"runtime-{context}"
runtime.mkdir(exist_ok=True)
options=runtime/"options.txt"
if not options.exists():
    options.write_text("onboardAccessibility:false\nlang:en_us\nnarrator:0\ntutorialStep:none\npauseOnLostFocus:false\nmaxFps:60\nguiScale:2\nresourcePacks:[]\n")
lines=[line for line in options.read_text().splitlines() if not line.startswith(("fullscreen:","gamma:"))]
if context!='uat':
    lines=[line for line in lines if not line.startswith('enableVsync:')]+['enableVsync:false']
options.write_text("\n".join(lines)+f"\nfullscreen:{'true' if context=='uat' else 'false'}\ngamma:1.0\n")
env = dict(os.environ)
import psutil
for process in psutil.process_iter(["name", "cmdline", "uids"]):
    args = process.info["cmdline"] or []
    if process.info["name"] == "Xwayland" and process.info["uids"].real == os.getuid() and "-auth" in args:
        env.update(DISPLAY=args[1], XAUTHORITY=args[args.index("-auth")+1])
        break
env.pop("WAYLAND_DISPLAY", None)
stop,thread=start(data/"frames",control_url)
native=None
if context=='uat':
    from . import native_input
    native=native_input.start(data,control_url)
try:
    address=os.environ.get("MC_SERVER_ADDRESS") or startup.get("server_address","127.0.0.1:25565")
    extra=['-PplayerReference'] if os.environ.get('MC_PLAYER_REFERENCE')=='1' else []
    code=subprocess.call([str(app / "build.sh"),"runClient",f"-PcameraId={context}",f"-PserverAddress={address}",*extra],env=env)
finally:
    stop.set();thread.join(6)
    if native:native[0].set();native[1].join(13)
raise SystemExit(code)

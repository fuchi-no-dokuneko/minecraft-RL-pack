import os
import subprocess
from lab.paths import ROOT,PORTS
from lab.desktop import x11_environment

env=x11_environment()
port=PORTS["instance_"+os.environ.get("RL_OBSERVER_INSTANCE","a")]["port"]
result=subprocess.run([str(ROOT/'tools/build-mod.sh'),'runClient',
 f'--args=--username LabObserver --quickPlayMultiplayer 127.0.0.1:{port} --width 640 --height 480'],
 cwd=ROOT,env=env)
raise SystemExit(result.returncode)

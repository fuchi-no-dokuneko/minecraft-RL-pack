import os
import subprocess
import psutil
from lab.paths import ROOT,PORTS

env=os.environ.copy()
for process in psutil.process_iter(['name','cmdline']):
    if process.info['name']=='Xwayland':
        args=process.info['cmdline'] or []
        if '-auth' in args and args[1].startswith(':'):
            env['DISPLAY']=args[1]
            env['XAUTHORITY']=args[args.index('-auth')+1]
            break
else:
    raise SystemExit('No desktop Xwayland display available')
port=PORTS["instance_"+os.environ.get("RL_OBSERVER_INSTANCE","a")]["port"]
result=subprocess.run([str(ROOT/'tools/build-mod.sh'),'runClient',
 f'--args=--username LabObserver --quickPlayMultiplayer 127.0.0.1:{port} --width 640 --height 480'],
 cwd=ROOT,env=env)
raise SystemExit(result.returncode)

import os
import subprocess
import sys
import psutil
from pathlib import Path

env=dict(os.environ)
for process in psutil.process_iter(['name','cmdline','uids']):
    args=process.info['cmdline'] or []
    if process.info['name']=='Xwayland' and process.info['uids'].real==os.getuid() and '-auth' in args:
        env.update(DISPLAY=args[1],XAUTHORITY=args[args.index('-auth')+1])
        break
else:
    raise SystemExit('Desktop Xwayland display unavailable')
env.pop('WAYLAND_DISPLAY',None)
preload=[] if env.get('UAT_ALLOW_RESOURCE_SAMPLING')=='1' else [
    '--import',str(Path(__file__).with_name('browser_scope.mjs').resolve())]
raise SystemExit(subprocess.call(['node',*preload,*sys.argv[1:]],env=env))

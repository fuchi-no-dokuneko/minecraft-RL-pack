import os
import subprocess
import sys
import psutil

env=dict(os.environ)
for process in psutil.process_iter(['name','cmdline','uids']):
    args=process.info['cmdline'] or []
    if process.info['name']=='Xwayland' and process.info['uids'].real==os.getuid() and '-auth' in args:
        env.update(DISPLAY=args[1],XAUTHORITY=args[args.index('-auth')+1])
        break
else:
    raise SystemExit('Desktop Xwayland display unavailable')
env.pop('WAYLAND_DISPLAY',None)
raise SystemExit(subprocess.call(['node',*sys.argv[1:]],env=env))

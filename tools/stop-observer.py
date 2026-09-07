import json
import psutil
from lab.paths import ROOT

stopped=[]
for p in psutil.process_iter(['pid','cmdline']):
    args=p.info['cmdline'] or []
    if 'net.fabricmc.devlaunchinjector.Main' not in args:continue
    if not any(str(ROOT) in a or '/AI-agent/OPENAI/minecraft/' in a for a in args):continue
    p.terminate()
    try:p.wait(timeout=15)
    except psutil.TimeoutExpired:p.kill();p.wait(timeout=5)
    stopped.append(p.pid)
print(json.dumps({'stopped_observers':stopped}))

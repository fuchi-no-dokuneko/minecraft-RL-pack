import argparse
import json
import subprocess
import psutil
from .paths import ROOT, VENV, TLS, PORTS, CONFIG, environment
from .prepare import prepare
from .process_state import status, stop, state_path

def start(name,refresh_mod=True):
    if status(name)['running']:
        return status(name)
    run = prepare(name,refresh_mod)
    if name=='api':
        command = [str(VENV), '-m', 'lab.web']
    else:
        command = [str(ROOT/'.local-tool/jdk/bin/java'),
          '-Djava.net.preferIPv4Stack=true', '-Xms256m',
          f"-Xmx{CONFIG['max_heap_mb']}m",
          f"-Drl.port={PORTS['rpc_'+name]['port']}",f'-Drl.tls={TLS}',
          f'-Drl.assets={ROOT/"assets"}',
          f'-Drl.config={ROOT/"server/config/content-config"}',
          '-jar',str(ROOT/'mod/.local-tool-app/fabric-server.jar'),'nogui']
    with (run/'console.log').open('ab') as log:
        p = subprocess.Popen(command, cwd=run, env=environment(),
          stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
          start_new_session=True)
    state_path(name).write_text(json.dumps({'pid':p.pid,
      'create_time':psutil.Process(p.pid).create_time(), 'command':command}))
    return status(name)

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['start','stop','status'])
    parser.add_argument('instance', choices=['a','b','api'])
    args = parser.parse_args()
    print(json.dumps(globals()[args.command](args.instance)))

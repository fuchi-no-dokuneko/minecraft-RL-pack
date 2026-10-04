import os
import subprocess
from contextlib import contextmanager
from pathlib import Path
from mc_platform.instances import InstanceManager


@contextmanager
def alternate_endpoint():
    root=Path.cwd();manager=InstanceManager(root)
    paths=[root/f'{app}/config/port-config.yaml' for app in ['03-control-platform','05-mcp-gateway']]
    saved=[p.read_text() for p in paths];old=os.environ.get('MC_CONTROL_URL')
    def service(app,stop=False):
        subprocess.run([str(root/app/'start.sh'),*(['--stop'] if stop else [])],check=True,capture_output=True)
    manager.stop('a');manager.stop('b')
    service('05-mcp-gateway',True);service('03-control-platform',True)
    try:
        for p,text,port in zip(paths,saved,[18443,18444]):
            p.write_text(text.replace('8443',str(port)).replace('8444',str(port)))
        os.environ['MC_CONTROL_URL']='https://127.0.0.2:18443'
        service('03-control-platform');service('05-mcp-gateway')
        yield manager.start('a',25565)
    finally:
        manager.stop('a');service('05-mcp-gateway',True);service('03-control-platform',True)
        for p,text in zip(paths,saved):p.write_text(text)
        if old is None:os.environ.pop('MC_CONTROL_URL',None)
        else:os.environ['MC_CONTROL_URL']=old
        service('03-control-platform');manager.start('a',25565)

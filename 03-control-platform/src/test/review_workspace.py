"""Manage only the isolated native world used by review regressions."""
import os,sys,subprocess
from pathlib import Path
from mc_platform.instances import InstanceManager

ROOT=Path(__file__).resolve().parents[3]
AREA=Path(os.environ.get('MC_REVIEW_ROOT',str(ROOT/'fan-out/review-fixes/native'))).resolve()
URL='https://127.0.0.1:18443'

def environment():
    tests=[str(p/'src/test') for p in ROOT.glob('[0-9][0-9]-*') if p.is_dir()]
    return dict(os.environ,MC_CONTROL_URL=URL,MC_CONTROL_CA=str(AREA/'03-control-platform/data/tls.crt'),
        PYTHONPATH=os.pathsep.join(tests+[str(ROOT/'01-contracts-sdk/.local-tool-app/generated')]))

def setup():
    AREA.mkdir(parents=True,exist_ok=True)
    for name in ['.local-tool','02-minecraft-runtime/.local-tool-app','02-minecraft-runtime/build',
                 '02-minecraft-runtime/config','07-webui/dist']:
        path=AREA/name;path.parent.mkdir(parents=True,exist_ok=True)
        if not path.exists():path.symlink_to(ROOT/name,target_is_directory=True)
    for app,port in [('03-control-platform',18443),('05-mcp-gateway',18444)]:
        folder=AREA/app/'config';folder.mkdir(parents=True,exist_ok=True)
        for name in ('config.yaml','port-config.yaml'):
            text=(ROOT/app/'config'/name).read_text()
            if name.startswith('port'):text=text.replace('8443','18443').replace('8444','18444')
            (folder/name).write_text(text)
    (AREA/'fan-out').mkdir(exist_ok=True)

def service(app,module,stop=False):
    command=[str(ROOT/app/'.local-tool-app/venv/bin/python'),'-m','mc_contracts.process',
             str(AREA/app),module,'--preserve-detached']
    if stop:command.append('--stop')
    subprocess.run(command,env=environment(),check=True)

if __name__=='__main__':
    setup();os.environ.update(environment());manager=InstanceManager(AREA)
    operation=sys.argv[1]
    if operation=='start':
        service('03-control-platform','mc_platform.service')
        service('05-mcp-gateway','mc_mcp.service')
        print(manager.start('a',25585,'full'))
    elif operation=='restart':
        manager.stop('a');print(manager.start('a',25585,'full'))
    elif operation=='gateway':
        service('05-mcp-gateway','mc_mcp.service',True)
        service('05-mcp-gateway','mc_mcp.service')
    elif operation=='platform':
        service('03-control-platform','mc_platform.service',True)
        service('03-control-platform','mc_platform.service')
    elif operation=='stop':
        manager.stop('a')
        service('05-mcp-gateway','mc_mcp.service',True)
        service('03-control-platform','mc_platform.service',True)
    elif operation=='run':
        sys.exit(subprocess.call(sys.argv[2:],cwd=AREA,env=environment()))

import json,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.instances import InstanceManager
from mc_platform.prepare import prepare
from mc_contracts.process import stop
from system_compare import compare
from system_sessions import SystemSessions

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b');manager.stop('b')
folder=root/'fan-out/system-replay';folder.mkdir(exist_ok=True)
for pattern in ('*.json','*.jsonl'):
    for path in folder.glob(pattern):path.unlink()
process=None;sessions=None
try:
    app=root/'02-minecraft-runtime';run=prepare(root,'system-probe',25566)
    state=run/'probe-state.json';saved=json.loads(state.read_text()) if state.exists() else {}
    saved=dict(world_uuid=saved.get('world_uuid',str(uuid4())),incarnation=saved.get('incarnation',0)+1)
    state.write_text(json.dumps(saved))
    shutil.copy2(app/'build/libs/minecraft-runtime-dev-probe.jar',run/'mods/probe.jar')
    names=['system-result.json','system-control.json','system-authorized.json','system-weapon-restriction.json']+[f'{kind}-{i}.jsonl' for kind in ('system-trace','path-search') for i in range(3)]
    for name in names:(run/name).unlink(missing_ok=True)
    command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true','-Xms128m','-Xmx1024m',
        '-Dmc.probe.system=true',f'-Dmc.world={saved["world_uuid"]}',f'-Dmc.incarnation={saved["incarnation"]}','-Dmc.composition=control',
        f'-Dmc.ca={root}/03-control-platform/data/tls.crt','-jar',str(app/'.local-tool-app/fabric-server.jar'),'nogui']
    with (folder/'console.log').open('wb') as log:
        process=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    (folder/'launch.json').write_text(json.dumps(dict(command=command,pid=process.pid,mods=sorted(p.name for p in (run/'mods').iterdir())),indent=2))
    print('SYSTEM_PROBE_STARTED',process.pid,flush=True);end=time.monotonic()+480
    sessions=SystemSessions(saved,folder,run)
    while not (run/'system-result.json').exists():
        assert process.poll() is None,('PROBE_EXIT',process.returncode)
        assert time.monotonic()<end,'PROBE_TIMEOUT'
        sessions.pump();time.sleep(.25)
    for name in names:shutil.copy2(run/name,folder/name)
    compare(folder)
except Exception as error:
    if not (folder/'result.json').exists():
        (folder/'result.json').write_text(json.dumps(dict(status='FAIL',error=str(error)),indent=2))
    raise
finally:
    if sessions is not None:sessions.close()
    if process is not None:
        if process.poll() is None:stop(psutil.Process(process.pid))
        process.wait()
        for name in names:
            if (run/name).exists():shutil.copy2(run/name,folder/name)
    if previous.get('running'):print('B_RESTORED',manager.start('b',25566,
        previous.get('composition','control'),settings=previous.get('settings')),flush=True)

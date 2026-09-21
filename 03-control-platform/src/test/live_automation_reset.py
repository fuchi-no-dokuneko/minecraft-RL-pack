import json,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.instances import InstanceManager
from mc_platform.prepare import prepare
from mc_contracts.process import stop

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b');manager.stop('b')
folder=root/'fan-out/automation-reset';folder.mkdir(exist_ok=True);process=None
try:
    app=root/'02-minecraft-runtime';run=prepare(root,'automation-probe',25566)
    state=run/'probe-state.json';saved=json.loads(state.read_text()) if state.exists() else {}
    saved=dict(world_uuid=saved.get('world_uuid',str(uuid4())),incarnation=saved.get('incarnation',0)+1)
    state.write_text(json.dumps(saved));shutil.copy2(app/'build/libs/minecraft-runtime-dev-probe.jar',run/'mods/probe.jar')
    name='automation-result.json'
    (run/name).unlink(missing_ok=True);(folder/name).unlink(missing_ok=True)
    command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true','-Xms128m','-Xmx1024m',
        '-Dmc.probe.automation=true',f'-Dmc.world={saved["world_uuid"]}',f'-Dmc.incarnation={saved["incarnation"]}',
        '-Dmc.composition=control',f'-Dmc.ca={root}/03-control-platform/data/tls.crt',
        '-jar',str(app/'.local-tool-app/fabric-server.jar'),'nogui']
    with (folder/'console.log').open('wb') as log:
        process=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    (folder/'launch.json').write_text(json.dumps(dict(command=command,pid=process.pid),indent=2))
    print('NATIVE_AUTOMATION_RESET_STARTED',flush=True);end=time.monotonic()+240
    while not (run/name).exists():
        assert process.poll() is None,('PROBE_EXIT',process.returncode)
        assert time.monotonic()<end,'PROBE_TIMEOUT'
        time.sleep(.25)
    result=json.loads((run/name).read_text())
    assert result['before']['containers']!=result['dirty']['containers'],'NO_NATIVE_CONTAINER_MUTATION'
    assert result['status']=='PASS',result
    print('NATIVE_AUTOMATED_CONTAINER_AND_SCHEDULE_RESET_PASS',flush=True)
finally:
    if process is not None:
        if process.poll() is None:stop(psutil.Process(process.pid))
        process.wait()
        if (run/name).exists():shutil.copy2(run/name,folder/name)
    if previous.get('running'):print('B_RESTORED',manager.start('b',25566,previous.get('composition','full')),flush=True)

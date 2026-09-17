import json,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.instances import InstanceManager
from mc_platform.prepare import prepare
from mc_contracts.process import stop

root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b');manager.stop('b')
folder=root/'fan-out/hunger-reference';folder.mkdir(exist_ok=True);process=None
names=['hunger-result.json','hunger-trace.jsonl']
try:
    app=root/'02-minecraft-runtime';run=prepare(root,'hunger-probe',25566)
    state=run/'probe-state.json';saved=json.loads(state.read_text()) if state.exists() else {}
    saved=dict(world_uuid=saved.get('world_uuid',str(uuid4())),incarnation=saved.get('incarnation',0)+1)
    state.write_text(json.dumps(saved));shutil.copy2(app/'build/libs/minecraft-runtime-dev-probe.jar',run/'mods/probe.jar')
    for name in names:
        (run/name).unlink(missing_ok=True);(folder/name).unlink(missing_ok=True)
    command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true','-Xms128m','-Xmx1024m',
        '-Dmc.probe.hunger=true',f'-Dmc.world={saved["world_uuid"]}',f'-Dmc.incarnation={saved["incarnation"]}','-Dmc.composition=control',
        f'-Dmc.ca={root}/03-control-platform/data/tls.crt','-jar',str(app/'.local-tool-app/fabric-server.jar'),'nogui']
    with (folder/'console.log').open('wb') as log:
        process=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    (folder/'launch.json').write_text(json.dumps(dict(command=command,pid=process.pid,mods=sorted(p.name for p in (run/'mods').iterdir())),indent=2))
    print('HUNGER_REFERENCE_STARTED',process.pid,flush=True);end=time.monotonic()+240
    while not (run/names[0]).exists():
        assert process.poll() is None,('PROBE_EXIT',process.returncode)
        assert time.monotonic()<end,'PROBE_TIMEOUT'
        time.sleep(.25)
    result=json.loads((run/names[0]).read_text());assert result['status']=='PASS',result
    cases={c['case']:c['final'] for c in result['cases']}
    assert cases['starvation']['health']==17 and cases['eating']['food']==14
    assert cases['saturated_regeneration']['health']>10 and cases['slow_regeneration']['health']>10
    assert cases['sprint_travel_stats']['saturation']<5
    print('NATIVE_BASE_PLAYER_HUNGER_FIVE_CASES_PASS',flush=True)
finally:
    if process is not None:
        if process.poll() is None:stop(psutil.Process(process.pid))
        process.wait()
        for name in names:
            if (run/name).exists():shutil.copy2(run/name,folder/name)
    if previous.get('running'):print('B_RESTORED',manager.start('b',25566,previous.get('composition','full')),flush=True)

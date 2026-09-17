import json,os,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.prepare import prepare
from mc_contracts.process import stop


def run(root,mode,world,incarnation):
    app=root/'02-minecraft-runtime';run=prepare(root,'redstone-probe',25566)
    evidence=root/'fan-out'/('redstone-'+mode.lower());evidence.mkdir(exist_ok=True)
    shutil.copy2(app/'build/libs/minecraft-runtime-dev-probe.jar',run/'mods/redstone-probe.jar')
    if mode=='VANILLA':(run/'mods/runtime.jar').unlink()
    for name in ['result.json']+[f'trace-{i}.jsonl' for i in range(3)]:
        (run/name).unlink(missing_ok=True)
    command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true',
        '-Xms128m','-Xmx1024m',f'-Dmc.probe.mode={mode}',f'-Dmc.world={world}',
        f'-Dmc.incarnation={incarnation}','-Dmc.composition=control',
        f'-Dmc.ca={root}/03-control-platform/data/tls.crt','-jar',
        str(app/'.local-tool-app/fabric-server.jar'),'nogui']
    with (evidence/'console.log').open('wb') as log:
        process=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,
            stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    info=dict(mode=mode,pid=process.pid,command=command,mods=sorted(p.name for p in (run/'mods').iterdir()))
    (evidence/'launch.json').write_text(json.dumps(info,indent=2))
    print('REDSTONE_STARTED',mode,process.pid,flush=True)
    try:
        end=time.monotonic()+180
        while not (run/'result.json').exists():
            assert process.poll() is None,('PROBE_EXIT',mode,process.returncode)
            assert time.monotonic()<end,('PROBE_TIMEOUT',mode)
            time.sleep(.25)
        for name in ['result.json']+[f'trace-{i}.jsonl' for i in range(3)]:
            shutil.copy2(run/name,evidence/name)
        print('REDSTONE_FINISHED',mode,flush=True)
    finally:
        stop(psutil.Process(process.pid) if process.poll() is None else None);process.wait()
    return evidence

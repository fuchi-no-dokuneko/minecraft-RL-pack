import argparse,json,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.instances import InstanceManager
from mc_platform.prepare import prepare
from mc_contracts.process import stop

parser=argparse.ArgumentParser();parser.add_argument('--output',default='fan-out/patrol-reference')
args=parser.parse_args();root=Path.cwd();manager=InstanceManager(root)
prior=manager.status('a')
folder=Path(args.output);folder.mkdir(parents=True,exist_ok=True);process=None
app=root/'02-minecraft-runtime';run=prepare(root,'patrol-probe',25565)
state=run/'probe-state.json';saved=json.loads(state.read_text()) if state.exists() else {}
saved=dict(world_uuid=saved.get('world_uuid',str(uuid4())),incarnation=saved.get('incarnation',0)+1)
state.write_text(json.dumps(saved));shutil.copy2(app/'build/libs/minecraft-runtime-dev-probe.jar',run/'mods/probe.jar')
name='patrol-reference-result.json';(run/name).unlink(missing_ok=True)
command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true','-Xms128m','-Xmx1024m',
    '-Dmc.probe.patrol=true',f'-Dmc.world={saved["world_uuid"]}',f'-Dmc.incarnation={saved["incarnation"]}',
    '-Dmc.composition=control',f'-Dmc.ca={root}/03-control-platform/data/tls.crt',
    '-jar',str(app/'.local-tool-app/fabric-server.jar'),'nogui']
try:
    manager.stop('a')
    with (folder/'console.log').open('wb') as log:
        process=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    (folder/'launch.json').write_text(json.dumps(dict(command=command,pid=process.pid),indent=2))
    end=time.monotonic()+240
    while not (run/name).exists():
        assert process.poll() is None,('PROBE_EXIT',process.returncode)
        assert time.monotonic()<end,'PROBE_TIMEOUT'
        time.sleep(.25)
    result=json.loads((run/name).read_text());print(json.dumps(result),flush=True)
    assert result['status']=='PASS',result
finally:
    if process is not None:
        if process.poll() is None:stop(psutil.Process(process.pid))
        process.wait()
    if (run/name).exists():shutil.copy2(run/name,folder/name)
    if prior.get('running'):
        manager.start('a',prior['port'],prior['composition'],settings=prior.get('settings',{}))

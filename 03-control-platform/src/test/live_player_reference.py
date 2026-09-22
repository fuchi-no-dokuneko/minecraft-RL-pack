import json,os,shutil,subprocess,sys
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

extended='--extended' in sys.argv
root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/('fan-out/player-reference-extended' if extended else 'fan-out/player-reference');folder.mkdir(exist_ok=True);probe=None
camera=root/'06-camera-runtime';data=camera/'data/reference';data.mkdir(exist_ok=True)
for name in ('command.json','result.json'):(data/name).unlink(missing_ok=True)
launcher=[str(camera/'start.sh'),'--context','reference']
client=False;manager.stop('b')
try:
    probe=AutomationProcess(folder,'player',[f'-Dmc.probe.client.path={data}',f'-Dmc.probe.player.extended={str(extended).lower()}'])
    result_name=probe.start('immediate')
    env=dict(os.environ,MC_PLAYER_REFERENCE='1',MC_SERVER_ADDRESS='127.0.0.1:25566')
    started=subprocess.run(launcher,env=env,check=True,capture_output=True,text=True)
    (folder/'client-start.json').write_text(started.stdout);client=True
    rows=probe.wait(result_name,timeout=600)
    assert isinstance(rows,list),rows
    differences=[dict(case=r['case'],role=r['role'],ticks=len(r['differences'])) for r in rows if r['differences']]
    result=dict(status='FAIL' if differences else 'PASS',cases=len(rows),differences=differences)
    (folder/'result.json').write_text(json.dumps(result,indent=2))
    assert len(rows)==(12 if extended else 14) and not differences,result
    print('NATIVE_CLIENT_PLAYER_REFERENCE_MATRIX_PASS',flush=True)
finally:
    if client:subprocess.run([*launcher,'--stop'],check=True)
    if probe is not None:
        probe.close()
        for path in probe.run.glob('player-*.json*'):shutil.copy2(path,folder/path.name)
    if (data/'console.log').exists():shutil.copy2(data/'console.log',folder/'client-console.log')
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)

"""Run a rebuilt world and fresh Gym bindings while keeping two JVMs maximum."""
import json,os,subprocess,sys
from pathlib import Path
from mc_platform.instances import InstanceManager
from mc_contracts.client import Client

root=Path.cwd();out=root/os.environ.get('MC_FRESH_EVIDENCE','fan-out/uat20261006-run/fresh')
report=json.loads((out/('resume-result.json' if (out/'resume-result.json').exists() else 'result.json')).read_text())
assert report['status']=='PASS'
fresh=Path(report['commands'][0]['cwd']);manager=InstanceManager(root)
instance=os.environ.get('MC_FRESH_INSTANCE','a')
prior=manager.status(instance);result=dict(fresh_root=str(fresh),replaced_instance=instance)
tools=fresh/'02-minecraft-runtime/.local-tool-app';tools.mkdir(exist_ok=True)
for name in ['fabric-server.jar','fabric-api.jar','launcher-cache']:
    link=tools/name
    if not link.exists():link.symlink_to(root/'02-minecraft-runtime/.local-tool-app'/name)
data=fresh/'03-control-platform/data';data.mkdir(exist_ok=True)
ca=data/'tls.crt'
if not ca.exists():ca.symlink_to(root/'03-control-platform/data/tls.crt')
python=fresh/'04-rl-toolkit/.local-tool-app/venv/bin/python'
try:
    subprocess.run([root/'.local-tool/bin/uv','pip','install','--offline','--python',python,
        '--no-deps','-e',fresh/'03-control-platform'],check=True,
        env=dict(os.environ,UV_CACHE_DIR=str(root/'.local-tool/uv-cache')))
    manager.stop(instance)
    env=dict(os.environ,MC_FRESH_ROOT=str(fresh),MC_FRESH_EVIDENCE=str(out),
        MC_FRESH_GAME_PORT=str(prior['port']),
        PYTHONPATH=str(fresh/'01-contracts-sdk/.local-tool-app/generated'))
    with (out/'live-console.log').open('w') as log:
        run=subprocess.run([python,Path(__file__).with_name('fresh_route.py')],cwd=fresh,
            env=env,stdout=log,stderr=subprocess.STDOUT)
    result['exit_code']=run.returncode
    assert run.returncode==0,'See live-console.log'
    result['status']='PASS'
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    InstanceManager(fresh).stop('fresh-uat')
    result['restored_instance']=manager.start(instance,prior['port'],prior['composition'],settings=prior.get('settings'))
    client=Client();state=result['restored_instance']
    try:client.wait_world(state['world_uuid'],state['incarnation'],timeout=180)
    finally:client.close()
    (out/'live-result.json').write_text(json.dumps(result,indent=2))

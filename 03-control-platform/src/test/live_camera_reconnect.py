import json,time,subprocess
from pathlib import Path
import psutil
from mc_platform.instances import InstanceManager
from mc_contracts.client import Client
from live_session import LiveWorld

root=Path(__file__).resolve().parents[3]
def render_pid():
    for p in psutil.process_iter(['pid','cmdline']):
        cmd=p.info['cmdline'] or []
        if '-Dcamera.id=uat' in cmd and 'net.fabricmc.devlaunchinjector.Main' in cmd:return p.pid
    raise AssertionError('native UAT client not running')

pid=render_pid();client=Client();manager=InstanceManager(root)
before=manager.status('a');t=LiveWorld('b','camera-reconnect-world-b')
log=root/'06-camera-runtime/data/uat/console.log';offset=log.stat().st_size
report=dict(client_pid_before=pid,world_a_before=before,world_b_tick_before=t.world['tick'])
try:
    manager.stop('a')
    for _ in range(10):t.step(10)
    report['world_b_tick_after']=t.world['tick']
    assert report['world_b_tick_after']-report['world_b_tick_before']==100
    after=manager.start('a',25565,'full')
    a=client.wait_world(after['world_uuid'],after['incarnation'])
    assert after['incarnation']==before['incarnation']+1
    deadline=time.monotonic()+60
    while 'CAMERA_CONNECTED' not in log.read_text()[offset:]:
        if time.monotonic()>deadline:raise AssertionError('reconnect timeout')
        time.sleep(.25)
    report['client_pid_after']=render_pid();assert report['client_pid_after']==pid
    report['world_a_after']=after
    report['full']=client.call(a,'GetCapabilities')
    report['control']=t.call('GetCapabilities')
    assert len(report['full']['modules'])==10 and len(report['control']['modules'])==8
    assert 'camera.observe' in {c['capability_id'] for c in report['full']['capabilities']}
    assert 'camera.observe' not in {c['capability_id'] for c in report['control']['capabilities']}
    report['result']='PASS'
    subprocess.run([str(root/'03-control-platform/.local-tool-app/venv/bin/python'),
        str(root/'03-control-platform/src/test/native_patrol_demo.py')],cwd=root,check=True)
    print('NATIVE_CAMERA_RECONNECT_TWO_COMPOSITIONS_B_ISOLATION_PASS')
finally:
    t.close();client.close()
    Path('fan-out/camera-reconnect.json').write_text(json.dumps(report,indent=2))

import json
import signal
from pathlib import Path
from live_session import LiveWorld
from mc_platform.instances import InstanceManager
from mc_contracts.process import owned

manager=InstanceManager(Path.cwd());t=LiveWorld('a','mc186-restart-before');rows=[]
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=.5,z=-14.5)],
        stop_spec=dict(tick_limit=500,castle_success=False)))
    rows.append(dict(t.world));t.close();manager.stop('a')
    manager.start('a',25565)
    t=LiveWorld('a','mc186-restart-clean')
    assert t.world['load_kind']=='CLEAN_RELOAD'
    assert t.world['task_definition']['stop_spec']['tick_limit']==500
    old=dict(t.world);rows.append(old)
    t.heartbeat.close();t.client.close()
    process=owned(manager.path('a')/'instance.json');assert process
    process.send_signal(signal.SIGKILL);process.wait(10)
    manager.start('a',25565)
    t=LiveWorld('a','mc186-restart-unclean')
    assert t.world['load_kind']=='UNCLEAN_RESET' and t.world['tick']==0
    assert t.world['task_definition']['stop_spec']['tick_limit']==500
    assert t.world['episode_id']!=old['episode_id']
    response=t.client.http.get(f"/api/episodes/{old['world_uuid']}/{old['incarnation']}/{old['episode_id']}")
    response.raise_for_status();aborted=response.json()
    assert aborted['episode']['status']=='ABORTED'
    t.call('SetConfig',dict(mode='SPRINT'));t.step(499)
    result=t.step(10)
    assert result['actual_ticks']==1 and result['tick_end']==500 and result['truncated']
    rows.append(dict(t.world))
    Path('fan-out/mc186-restart-result.json').write_text(json.dumps(dict(status='PASS',rows=rows,aborted=aborted,stop=result),indent=2))
    print('BUG_03_11_NATIVE_RESTART_PASS')
finally:
    if not t.client.http.is_closed:t.close()

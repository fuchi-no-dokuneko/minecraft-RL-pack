import json
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat
from live_session import LiveWorld

t=LiveWorld('b','act-switch')
try:
    results=[]
    for i in range(8):
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=3,z=-14.5)],
            config=dict(initial_stock=[dict(item_id='minecraft:paper',count=1)])))
        old=t.acquire('human_r')
        t.heartbeat.close();t.call('ReleaseEnvironment',dict(mode='PLAY'))
        t.env=t.call('AcquireEnvironment',dict(job_id='act-switch',mode='MANUAL'))['env_session_id']
        t.heartbeat=Heartbeat(t.world,t.env,t.leases)
        frame=dict(old,operation=dict(action_type='storage',args=dict(operation='withdraw',
            human_r_uuid=old['actor_uuid'],item=dict(item_id='minecraft:paper',count=1))))
        def send(op,args):
            c=Client()
            try:return c.call(t.world,op,args,t.env)
            finally:c.close()
        with ThreadPoolExecutor(2) as pool:
            act=pool.submit(send,'Act',dict(frame=frame,duration_ticks=100))
            hand=pool.submit(send,'TransferActor',dict(old,next_controller_id='next-user'))
            a,h=act.result(),hand.result()
        assert a['code'] in {'OK','BUSY','CONTROL_CONFLICT'},a
        if h['code']=='BUSY':
            time.sleep(.1);h=send('TransferActor',dict(old,next_controller_id='next-user'))
        assert h['code']=='OK',h
        fresh=dict(old,actor_session_id=h['actor_session_id']);t.leases[:]=[fresh]
        rejected=send('Act',dict(frame=old,duration_ticks=1));assert rejected['code']=='CONTROL_CONFLICT'
        time.sleep(.12)
        events=t.call('GetEvents')['events'];handoff=h['observation']['tick']
        applied=[e for e in events if e['event_type']=='STORAGE']
        assert len(applied)<=1 and all(e['tick']<=handoff for e in applied),events
        results.append(dict(submission=a,handoff=h,rejected=rejected,events=events))
        t.heartbeat.close();t.call('ReleaseEnvironment',dict(mode='FROZEN'))
        t.env=t.call('AcquireEnvironment',dict(job_id='act-switch',mode='TRAINING'))['env_session_id']
        t.heartbeat=Heartbeat(t.world,t.env,t.leases)
        t.call('ReleaseActor',dict(fresh,next_mode='EXTERNAL_WAIT'));t.leases.clear()
    Path('fan-out/act-switch-results.json').write_text(json.dumps(results,indent=2))
    print('ACT_HANDOFF_RACE_PASS',len(results))
finally:t.close()

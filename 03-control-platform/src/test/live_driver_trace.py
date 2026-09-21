import json,time
from pathlib import Path
from uuid import uuid4
from gameplay_probe import GameplayProbe
from control_trace import action_event

worlds=[];out={};records=[]
try:
    for name in ('a','b'):
        t=GameplayProbe(name,'driver-'+name+'-trace');worlds.append(t)
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=-10.5,z=-12.5)]))
        t.frame=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    frozen=[t.world.copy() for t in worlds];started=time.monotonic();time.sleep(5)
    for t,before in zip(worlds,frozen):
        t.call('Observe');assert t.world['tick']==0 and t.world['actors']==before['actors']
    out['frozen_wall_seconds']=time.monotonic()-started
    for cycle in range(3):
        for index,t in enumerate(worlds):
            start=t.world['tick'];before=t.actor()['position']
            frame=dict(t.frame,move=dict(world_dx=1 if index==0 else 0,world_dz=0 if index==0 else 1))
            args=dict(expected_tick=start,n_ticks=10,actions=[frame]);request=str(uuid4())
            value=t.call('Step',args,request_id=request)
            assert value['actual_ticks']==10 and value['tick_end']==start+10
            assert t.actor()['position'][0 if index==0 else 2]>before[0 if index==0 else 2]
            assert t.call('Step',args,request_id=request)==value
            event=action_event(t.events(),t.world,t.env,frame,request,start,before)
            records.append(dict(event=event,after=t.actor(),tick_end=value['tick_end']))
    for t in worlds:
        before=t.world.copy();count=len(t.events())
        invalid=dict(t.frame,actor_session_id=str(uuid4()),move=dict(world_dx=1,world_dz=0))
        t.step(10,[invalid],code='CONTROL_CONFLICT')
        t.call('Observe')
        assert t.world['tick']==before['tick'] and t.world['actors']==before['actors']
        assert len(t.events())==count
    out.update(status='PASS',actions=records,worlds=[t.world for t in worlds])
    print('DRIVER_TWO_WORLDS_THREAD_SESSIONS_FREEZE_RETRY_REJECT_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),actions=records);raise
finally:
    Path('fan-out/driver-trace-result.json').write_text(json.dumps(out,indent=2))
    for t in reversed(worlds):t.close()

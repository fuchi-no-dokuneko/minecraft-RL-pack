import time
from live_session import LiveWorld
from mc_contracts.heartbeat import Heartbeat

t=LiveWorld('b','play-actions')
def mode(value):
    t.heartbeat.close()
    t.call('ReleaseEnvironment',{'mode':value})
    result=t.call('AcquireEnvironment',{'job_id':'native-input-test','mode':'MANUAL'})
    t.env=result['env_session_id']
    t.heartbeat=Heartbeat(t.world,t.env,t.leases)
def act(frame,duration=4,**kwargs):
    return t.call('Act',dict(frame=frame,duration_ticks=duration),**kwargs)
def until(tick):
    deadline=time.monotonic()+5
    while t.world['tick']<tick:
        assert time.monotonic()<deadline
        time.sleep(.05);t.call('Observe')
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='human',species='human_r',x=-8,z=-12),
        dict(key='witch',species='witch_r',x=4,z=-12)]))
    h=t.acquire('human_r');w=t.acquire('witch_r')
    mode('PLAY')
    assert t.world['mode']=='PLAY'
    first=act(dict(h,move=dict(world_dx=1,world_dz=0)),80)
    until(first['applied_tick'])
    hp=t.actor('human_r')['position'][0]
    result=act(dict(w,move=dict(world_dx=0,world_dz=1)),4)
    until(result['input_end_tick']+2)
    assert t.actor('witch_r')['controller']=='EXTERNAL_WAIT'
    assert t.actor('human_r')['controller']=='EXTERNAL_ACTIVE'
    assert t.actor('human_r')['position'][0]>hp
    changed=t.call('TransferActor',dict(w,next_controller_id='next-input'))
    new=dict(w,actor_session_id=changed['actor_session_id']);t.leases[1]=new
    act(w,code='CONTROL_CONFLICT')
    looked=act(dict(new,look=dict(yaw=90,pitch=15)))
    until(looked['input_end_tick']+1)
    mode('FROZEN')
    before=t.world['tick'];p=t.actor('witch_r')['position']
    act(dict(new,move=dict(world_dx=1,world_dz=0)),code='STEP_REQUIRED')
    time.sleep(.2);t.call('Observe')
    assert t.world['tick']==before and t.actor('witch_r')['position']==p
    t.step(10,[dict(new,move=dict(world_dx=1,world_dz=0))])
    assert t.world['tick']==before+10 and t.actor('witch_r')['position'][0]>p[0]
    events=t.call('GetEvents')['events']
    applied=[e for e in events if e['event_type']=='ACTOR_ACTION']
    assert len(applied)==4,applied
    assert all(e['tick']==e['payload']['applied_tick'] for e in applied)
    assert all(e['payload']['game_thread'] and e['payload']['thread_name']=='Server thread' for e in applied)
    print('NATIVE_PLAY_ACT_AND_FROZEN_STEP_PASS',len(applied))
finally:t.close()

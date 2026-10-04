import time
from live_session import LiveWorld
from uat_recording import camera,ready,start,stop,cleanup

t=LiveWorld('a','mc188-uat-transfer')
try:
    actors=[dict(key=k,species='human_r',x=x,z=-12.5,souls=n)
        for k,x,n in [('sender1',-3.5,1),('recipient',.5,2147483646),('sender2',4.5,1)]]
    t.call('Reset',dict(scene='gameplay',actors=actors))
    recipient=t.world['actors'][1]['actor_uuid'];frames=[]
    for actor in [t.world['actors'][0],t.world['actors'][2]]:
        acquired=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='uat'))
        lease=dict(actor_uuid=actor['actor_uuid'],actor_session_id=acquired['actor_session_id'])
        t.leases.append(lease)
        frames.append(dict(lease,operation=dict(action_type='trade_souls',args=dict(
            recipient_actor_uuid=recipient,amount=1))))
    camera(t,(.5,67.5,-15.5),(.5,65,-12.5),75)
    start('transfer');time.sleep(4)
    t.step(1,frames,code='NO_CAPACITY');t.call('Observe');ready(t)
    assert [a['skills']['soul_balance'] for a in t.world['actors']]==[1,2147483646,1]
    time.sleep(5)
    t.step(1,frames[:1]);ready(t)
    assert [a['skills']['soul_balance'] for a in t.world['actors']]==[0,2147483647,1]
    time.sleep(6);print('transfer',stop('transfer'),flush=True)
finally:
    try:cleanup()
    finally:t.close()

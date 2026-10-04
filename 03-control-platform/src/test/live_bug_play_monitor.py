import time
from live_session import LiveWorld

t=LiveWorld('a','mc185-play-monitor')
try:
    t.call('Reset',dict(scene='castle_smoke'))
    t.call('SetConfig',dict(mode='PLAY'))
    before=next(w for w in t.client.worlds() if w['world_uuid']==t.world['world_uuid'])
    deadline=time.monotonic()+5
    while time.monotonic()<deadline:
        time.sleep(.2)
        after=next(w for w in t.client.worlds() if w['world_uuid']==t.world['world_uuid'])
        if after['tick']>=before['tick']+10:break
    assert after['tick']>=before['tick']+10
    assert before['snapshot_id']!=after['snapshot_id'] and before['episode_id']==after['episode_id']
    t.trace.append(dict(operation='WorldListWithoutObserve',before=before,after=after))
    t.call('SetConfig',dict(mode='FROZEN'))
    print('BUG_14_NATIVE_MONITOR_PASS',before['tick'],after['tick'])
finally:t.close()

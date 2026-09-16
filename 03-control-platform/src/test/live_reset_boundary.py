import json
import time
from pathlib import Path
from uuid import uuid4
from live_session import LiveWorld

t=LiveWorld('b','reset-boundary')
try:
    t.call('SetConfig',dict(mode='PLAY'))
    time.sleep(.2)
    t.call('Observe')
    assert t.world['tick']>0
    before=dict(t.world);key=str(uuid4())
    result=t.call('Reset',request_id=key)
    assert t.world['tick']==0 and t.world['mode']=='FROZEN'
    episode=t.world['episode_id']
    repeated=[t.client.call(before,'Reset',{},t.env,key) for _ in range(3)]
    assert all(row==result for row in repeated)
    time.sleep(.5)
    t.call('Observe')
    assert t.world['tick']==0 and t.world['episode_id']==episode
    region=dict(dimension_id='minecraft:overworld',xmin=-1,ymin=63,zmin=-15,xmax=6,ymax=67,zmax=-8)
    light=t.call('GetRegionSnapshot',dict(region=region,fields=['light'],required_fields=['light']))
    assert light['coverage']['light']=='COMPLETE'
    Path('fan-out/reset-boundary-result.json').write_text(json.dumps(dict(
        before=before,result=result,repeated=repeated,after=t.world,light=light),indent=2))
    print('NATIVE_PLAY_RESET_FROZEN_LIGHT_RETRY_PASS',before['tick'],t.world['tick'])
finally:t.close()

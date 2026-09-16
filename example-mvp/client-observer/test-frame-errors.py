import gzip,json,time
from pathlib import Path
from lab.rpc import Client
from lab.observer import capture
from lab.frames import FrameGate

c=Client();root=Path('evidence/render/barrier')/str(time.time_ns());root.mkdir(parents=True)
records=[];before=c.call('Observe')
rgb,meta=capture(c,output=root/'valid');assert meta['ready'],meta
gate=FrameGate(meta['episode_id'],meta['actor_id'],meta['server_tick'],meta['resource_hash'],
 loaded_at_ns=meta['resource_loaded_at_ns'])
gate.accept(rgb,meta)
for label,change,expected in [('reused',{},'STALE_FRAME'),
 ('wrong_episode',{'episode_id':'wrong'},'FRAME_MISMATCH:episode_id'),
 ('old_tick',{'server_tick':meta['server_tick']-1},'FRAME_MISMATCH:server_tick')]:
    try:gate.accept(rgb,{**meta,**change});raise AssertionError('INVALID_FRAME_ACCEPTED')
    except ValueError as e:assert str(e)==expected;records.append({'case':label,'code':str(e)})
for label,args,code in [('native_old_tick',{'server_tick':before['tick']-1},'STALE_TICK'),
 ('missing_pack',{'pack':'missing'},'UNKNOWN_RESOURCE_PACK')]:
    rgb,result=capture(c,output=root/label,**args);records.append(result)
    assert rgb is None and not result['ready'] and result['code']==code,result
after=c.call('Observe');assert before['tick']==after['tick'];assert before['data']['actors']==after['data']['actors']
with gzip.open(root/'results.json.gz','wt') as f:json.dump({'records':records,'before':before,'after':after},f)
print(json.dumps({'pass':True,'cases':len(records),'tick_delta':after['tick']-before['tick'],'evidence':str(root)}));c.close()

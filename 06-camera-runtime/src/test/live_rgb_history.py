"""Native RGB retry, persisted payload and platform restart compatibility."""
import base64,json,sqlite3,zlib
from pathlib import Path
from uuid import uuid4
from mc_contracts.client import Client
from resource_fixture import ResourceWorld
from reconnect_probe import restart_platform,wait_reconciled

out={};t=ResourceWorld('b','mc176-rgb-history-trace')
try:
    oldrows=[json.loads(x) for x in Path('fan-out/mc175-two-rgb/b.jsonl').read_text().splitlines()]
    old=next(r for r in reversed(oldrows) if r['kind']=='step')
    reply=t.client.http.get(f"/api/operations/{t.world['world_uuid']}/{old['request_id']}").json()
    assert reply['status']=='COMPLETED' and len(base64.b64decode(reply['result']['frame']['rgb']))==196608
    out['old_compressed_frame_read']=True
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    actor=t.actor()['actor_uuid'];t.view('train-b','vanilla',mode='tracking',actor_uuid=actor,offset=[-3,4,0],fov=50)
    args=dict(expected_tick=0,n_ticks=10,actions=[t.acquire()],observation=dict(rgb=True,camera_id='train-b'))
    request_id=str(uuid4());world=dict(t.world);session=t.env
    first=t.call('Step',args,request_id=request_id)
    assert first['actual_ticks']==10 and first['frame']['tick']==10
    assert len(base64.b64decode(first['frame']['rgb']))==196608
    for _ in range(3):assert t.call('Step',args,request_id=request_id)==first
    before=t.call('Observe')['observation'];assert before['tick']==10
    key=(world['world_uuid'],world['incarnation'],request_id)
    with sqlite3.connect('file:03-control-platform/data/operations.sqlite3?mode=ro',uri=True) as db:
        blob=db.execute('SELECT result FROM operations WHERE world=? AND incarnation=? AND request=?',key).fetchone()[0]
    raw=zlib.decompress(blob);assert json.loads(raw)==first
    out.update(stored_bytes=len(blob),raw_bytes=len(raw),frame_id=first['frame']['frame_id'],request_id=request_id)
finally:t.close()

out['restart']=restart_platform();client=Client()
try:
    after=wait_reconciled(client,before)
    assert after['tick']==before['tick']==10
    assert client.call(world,'Step',args,session,request_id)==first
    end=client.call(after,'Observe')['observation']
    assert end['tick']==10 and end['actors']==after['actors']
    out.update(status='PASS',world_uuid=world['world_uuid'],episode_id=world['episode_id'],tick=10,
        duplicate_retries=4,restart_result_equal=True)
    Path('fan-out/mc176-rgb-history-result.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
finally:client.close()

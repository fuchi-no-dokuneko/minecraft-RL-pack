import json
from pathlib import Path
from uuid import uuid4
from live_session import LiveWorld

worlds=[LiveWorld('a','broadcast-a'),LiveWorld('b','broadcast-b')]
report=[];original=[t.world['effective_config']['spawn_regions'] for t in worlds]
try:
    targets=[dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
        episode_id=t.world['episode_id'],env_session_id=t.env) for t in worlds]
    regions=json.loads(json.dumps(original[0]));regions[0]['multipliers']={'witch_r':2}
    body=dict(broadcast_id=str(uuid4()),targets=targets,changes=dict(spawn_regions=regions))
    counts=[]
    for t in worlds:
        cursor=0
        while True:
            events=t.call('GetEvents',dict(after=cursor))['events']
            if not events:break
            cursor=events[-1]['event_seq']
        counts.append(cursor)
    for _ in range(3):
        response=worlds[0].client.http.post('/api/broadcasts',json=body)
        response.raise_for_status();value=response.json();report.append(dict(request=body,result=value))
        assert all(r['code']=='OK' and r['applied_tick']==t.world['tick'] for r,t in zip(value['results'],worlds)),value
    assert report[0]['result']==report[1]['result']==report[2]['result']
    for t,cursor in zip(worlds,counts):
        assert sum(e['event_type']=='CONFIG_APPLIED' for e in t.call('GetEvents',dict(after=cursor))['events'])==1
        assert t.call('GetSpawnConfig')['spawn']['regions'][0]['species']['witch_r']['effective_rate']==0
    partial=json.loads(json.dumps(body));partial['broadcast_id']=str(uuid4())
    partial['targets'][1]['env_session_id']='expired-session'
    partial['changes']['spawn_regions'][0]['multipliers']['witch_r']=3
    value=worlds[0].client.http.post('/api/broadcasts',json=partial).json()
    report.append(dict(request=partial,result=value))
    assert [r['code'] for r in value['results']]==['OK','CONTROL_CONFLICT'],value
    for t,multiplier in zip(worlds,[3,2]):
        t.call('Observe');assert t.world['effective_config']['spawn_regions'][0]['multipliers']['witch_r']==multiplier
    print('TWO_WORLD_BROADCAST_RETRY_PARTIAL_RESULT_PASS')
finally:
    for t,regions in zip(worlds,original):
        t.call('SetConfig',dict(spawn_regions=regions));t.heartbeat.close()
        t.call('ReleaseEnvironment',dict(mode='PLAY' if t is worlds[0] else 'FROZEN'));t.client.close()
    Path('fan-out/broadcast-native.json').write_text(json.dumps(report,indent=2))

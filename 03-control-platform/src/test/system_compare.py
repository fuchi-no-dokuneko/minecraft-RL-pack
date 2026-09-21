import json,math
from pathlib import Path
from system_expect import validate

VOLATILE={'world_uuid','incarnation','episode_id','snapshot_id','event_id','entity_uuid','entity_id',
          'source_entity_uuid','source_owner_entity_uuid','actor_session_id','death_id',
          'command_source_event_id','observer_count'}


def canonical(value,aliases=None):
    if aliases is None:
        aliases={"death:"+d['death_id']:"death:"+d['actor_uuid']+":"+str(d['life_index']) for d in value.get('deaths',[])}
    if isinstance(value,dict):return {k:canonical(v,aliases) for k,v in value.items() if k not in VOLATILE}
    if isinstance(value,list):return [canonical(v,aliases) for v in value]
    if isinstance(value,str):return aliases.get(value,value)
    return value


def difference(a,b,path=''):
    if isinstance(a,dict) and isinstance(b,dict):
        if a.keys()!=b.keys():return path+'.keys'
        return next((d for k in a if (d:=difference(a[k],b[k],path+'.'+k))),None)
    if isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):return path+'.length'
        return next((d for i,(x,y) in enumerate(zip(a,b)) if (d:=difference(x,y,path+f'[{i}]'))),None)
    if isinstance(a,(float,int)) and isinstance(b,(float,int)) and any(k in path for k in ('position','velocity','command_target')):
        return None if math.isclose(a,b,rel_tol=0,abs_tol=1e-6) else path
    return None if a==b else path


def compare(folder):
    for name in ('difference.json','result.json'):(folder/name).unlink(missing_ok=True)
    raw=[[json.loads(l) for l in (folder/f'system-trace-{i}.jsonl').read_text().splitlines()] for i in range(3)]
    for rows in raw:assert [r['tick'] for r in rows]==list(range(1001))
    base=[canonical(r) for r in raw[0]]
    for cycle in (1,2):
        for tick,(expected,source) in enumerate(zip(base,raw[cycle])):
            actual=canonical(source);path=difference(expected,actual)
            if path:
                (folder/'difference.json').write_text(json.dumps(dict(cycle=cycle,tick=tick,path=path,expected=expected,actual=actual),indent=2))
                (folder/'result.json').write_text(json.dumps(dict(status='FAIL',ticks=1000,replays=3,cycle=cycle,tick=tick,path=path),indent=2))
                raise AssertionError(('SYSTEM_REPLAY_DIFFERENCE',cycle,tick,path))
    counts=validate(raw[0])
    result=dict(status='PASS',ticks=1000,replays=3,event_counts=counts,
        observer_counts=[sorted({r.get('observer_count',0) for r in rows}) for rows in raw],
        cycles=json.loads((folder/'system-result.json').read_text()))
    (folder/'result.json').write_text(json.dumps(result,indent=2))
    print('NATIVE_PLAY_SPRINT_1000_TICKS_THREE_REPLAYS_PASS',counts,flush=True)

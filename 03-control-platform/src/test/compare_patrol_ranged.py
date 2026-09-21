import json,math
from pathlib import Path


def selected(case):
    states=[]
    for row in case['states']:
        state=dict(tick=row['tick'])
        for role in ('human','target'):
            a=row[role]
            state[role]={k:a.get(k) for k in ('position','velocity','health','inventory','simulation_updates')}
            if role=='human':state[role]['patrol']=a['patrol']
        states.append(state)
    events=[]
    for event in case['launches']+case['damage']:
        p=event['payload']
        events.append(dict(tick=event['tick'],kind=event['event_type'],
            weapon=p['weapon_snapshot'],damage=p.get('damage'),source=p['source_actor_uuid']))
    return dict(states=states,events=events,arrows=case['remaining_arrows'])


def equal(a,b,path=''):
    if isinstance(a,dict):
        assert a.keys()==b.keys(),path
        for k in a:
            if k!='target_entity_uuid':equal(a[k],b[k],path+'.'+k)
    elif isinstance(a,list):
        assert len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):equal(x,y,path+'.'+str(i))
    elif isinstance(a,float):assert math.isclose(a,b,abs_tol=1e-6,rel_tol=0),(path,a,b)
    else:assert a==b,(path,a,b)


out={}
try:
    a=json.loads(Path('fan-out/patrol-ranged-sprint-result.json').read_text())
    b=json.loads(Path('fan-out/patrol-ranged-frozen-result.json').read_text())
    assert a['status']==b['status']=='PASS'
    for x,y in zip(a['cases'],b['cases'],strict=True):
        assert x['weapon']==y['weapon'];equal(selected(x),selected(y),x['weapon'])
    out=dict(status='PASS',weapons=[c['weapon'] for c in a['cases']],position_tolerance=1e-6)
    print('NATIVE_RANGED_PACED_STEP_SPRINT_PARITY_PASS')
except Exception as error:out=dict(status='FAIL',error=repr(error));raise
finally:Path('fan-out/patrol-ranged-parity.json').write_text(json.dumps(out,indent=2))

def validate(rows):
    events=[e for row in rows for e in row['events']]
    def select(kind):return [e for e in events if e['event_type']==kind]
    assert not select('PROBE_ACTION_REJECTED'),select('PROBE_ACTION_REJECTED')
    phases=[(e['tick'],e['payload']['phase']) for e in select('PHASE_CHANGED')]
    assert phases==[(60,'NIGHT'),(180,'DAY'),(240,'NIGHT'),(480,'DAY'),(540,'NIGHT'),(780,'DAY'),(840,'NIGHT')],phases
    assert [e['tick'] for e in select('POTION_THROW')]==[10,400,500]
    assert [e['tick'] for e in select('POTION_REFILL')]==list(range(120,1001,120))
    born=select('BIRTH');assert len(born)==1 and born[0]['tick']==2
    assert born[0]['payload']['resource_delta']==-10
    removed=select('TNT_REMOVED');assert len(removed)==1 and removed[0]['tick']==69
    assert removed[0]['payload']['reason']=='RANGE' and removed[0]['payload']['travelled']==100
    dead={a['actor_uuid'] for a in rows[0]['actors'] if a['life_state']=='DEAD'}
    revived=[e for e in select('REVIVED') if e['payload']['actor_uuid'] in dead and e['payload']['life_index']==2]
    assert len(revived)==2 and {e['payload']['actor_uuid'] for e in revived}==dead and all(e['tick']==60 for e in revived),revived
    humans={a['actor_uuid'] for a in rows[0]['actors'] if a['species'].startswith('human_')}
    for row in rows:
        for brain in row['brains']:
            assert all(-16<=x<16 and -16<=z<16 for x,y,z in brain['nodes']),brain
        for a in row['actors']:
            if a['actor_uuid'] in humans:assert a['simulation_updates']==row['tick'],(row['tick'],a)
    witch=[next(a for a in r['actors'] if a['species']=='witch_r') for r in rows]
    assert max(a['position'][0] for a in witch)>witch[0]['position'][0]+.1
    orb=next(e for e in rows[100]['entities'] if e.get('souls')==5)
    assert orb['position'][0]>.6,orb
    assert any(e['type']=='minecraft:potion' for r in rows for e in r['entities'])
    return {kind:len(select(kind)) for kind in sorted({e['event_type'] for e in events})}

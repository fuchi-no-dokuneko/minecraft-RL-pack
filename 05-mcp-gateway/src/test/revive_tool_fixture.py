from collections import Counter
from gameplay_probe import GameplayProbe
from mc_contracts.client import Client

KINDS=('skeleton_r','zombie_r','creeper_r','witch_r')


def prepare():
    t=GameplayProbe('b','mcp-revive-fixture')
    try:
        actors=[dict(key='caster',species='witch_r',x=.5,z=-15.5)]
        actors += [dict(key='dead-'+k,species=k,x=-3+2*i,z=-9,dead=True,yaw=0) for i,k in enumerate(KINDS)]
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(pickup_species=[],initial_potions=1)))
        t.call('SetConfig',dict(mode='SPRINT'));return t.world
    finally:t.close()


def verify(world,before,request):
    old={a['actor_uuid']:a for a in before['actors'][1:]};deaths={d['actor_uuid']:d for d in before['deaths']}
    actors=[a for a in world['actors'] if a['actor_uuid'] in old]
    assert len(actors)==4 and world['ground_souls']==4
    for a in actors:
        prior=old[a['actor_uuid']]
        assert a['life_index']==prior['life_index']+1 and a['entity_uuid']!=prior['entity_uuid']
        assert a['health']==a['max_health'] and a['life_state']=='ALIVE'
        assert all(abs(x-y)<1e-6 for x,y in zip(a['position'],deaths[a['actor_uuid']]['position']))
    c=Client()
    try:
        events=c.call(world,'GetEvents')['events']
        revived=[e for e in events if e['event_type']=='REVIVED']
        assert {e['payload']['death_id'] for e in revived}=={d['death_id'] for d in deaths.values()}
        assert len(revived)==4
        throws=[e for e in events if e['event_type']=='POTION_THROW'];assert len(throws)==1
        assert throws[0]['payload']['request_id']==request
        hit=next(e for e in events if e['event_type']=='POTION_HIT');assert hit['payload']['request_id']==request
        region=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=16,ymin=63,ymax=72,zmin=-16,zmax=16)
        page=c.call(world,'GetRegionSnapshot',dict(region=region,fields=['living_entities','equipment'],page_size=256))
        assert not {a['entity_uuid'] for a in old.values()} & {r['entity_uuid'] for r in page['records']}
        rows=[r for r in page['records'] if 'equipment' in r and r['nbt'].get('Health',0)>0]
        assert Counter(r['entity_type'] for r in rows if r['entity_type']!='minecraft:player')==Counter({'minecraft:witch':2,'minecraft:skeleton':1,'minecraft:zombie':1,'minecraft:creeper':1})
        assert all(not r['equipment'] for r in rows if r.get('actor',{}).get('actor_uuid') in old)
        return dict(actors=actors,revived=revived,throw=throws[0],hit=hit,entities=rows)
    finally:c.close()

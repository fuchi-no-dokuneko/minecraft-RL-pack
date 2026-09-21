from damage_probe import DamageProbe
from gameplay_probe import cell

t=DamageProbe('b','damage-pages-native')
try:
    blocks=cell(-4,-13)+cell(4,-13)+[dict(x=x,y=64,z=-13,block='minecraft:lava') for x in (-4,4)]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='l',species='zombie_r',x=-3.5,z=-12.5),
        dict(key='r',species='zombie_r',x=4.5,z=-12.5)],config=dict(scene_blocks=blocks,pickup_species=[])))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(30)
    first=t.call('GetDamageLedger',dict(page_size=1));assert first['event_count']>=4
    t.step(25)
    frozen,events=t.ledger(snapshot_id=first['snapshot_id'])
    assert frozen['event_count']==first['event_count'] and frozen['total_damage']==first['total_damage']
    current,all_events=t.ledger();assert current['total_damage']>first['total_damage']
    assert all(e['payload']['source_kind']=='ENVIRONMENT' and e['payload']['weapon_snapshot'] is None for e in all_events)
    left=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=0,ymin=64,ymax=96,zmin=-16,zmax=16)
    right=dict(left,xmin=0,xmax=16)
    assert t.ledger(region=left)[0]['total_damage']+t.ledger(region=right)[0]['total_damage']==current['total_damage']
    empty=t.call('GetDamageLedger',dict(region=dict(left,dimension_id='minecraft:the_nether')))
    assert empty['total_damage']==0 and empty['events']==[]
    t.call('Reset',dict(scene='castle_smoke'))
    assert t.ledger()[0]['total_damage']==0
    t.call('GetDamageLedger',dict(snapshot_id=first['snapshot_id']),code='SNAPSHOT_EXPIRED')
    print('DAMAGE_ENVIRONMENT_PAGES_REGIONS_RESET_PASS')
finally:t.close()

from damage_probe import DamageProbe
from gameplay_probe import cell

t=DamageProbe('b','damage-gui-fixture')
try:
    blocks=cell(-4,-13)+cell(4,-13)+[dict(x=x,y=64,z=-13,block='minecraft:lava') for x in (-4,4)]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='l',species='zombie_r',x=-3.5,z=-12.5),
        dict(key='r',species='zombie_r',x=4.5,z=-12.5)],config=dict(scene_blocks=blocks,pickup_species=[],
        species_attributes=dict(zombie_r=dict(max_health=200)))))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(120)
    result,events=t.ledger();assert result['event_count']>16
    print('DAMAGE_GUI_NATIVE_FIXTURE_READY',result['event_count'],result['total_damage'])
finally:t.close()

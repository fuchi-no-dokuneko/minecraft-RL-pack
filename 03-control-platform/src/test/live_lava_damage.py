from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','lava-damage-native')
species=['skeleton_r','zombie_r','witch_r','creeper_r'];xs=[-12,-4,4,12]
try:
    actors=[dict(key=s,species=s,x=x+.5,z=-12.5) for s,x in zip(species,xs)]
    blocks=[b for x in xs for b in cell(x,-13)]
    blocks += [dict(x=x,y=64,z=-13,block='minecraft:lava') for x in xs]
    t.call('Reset',dict(scene='gameplay',actors=actors,config=dict(day_minutes=600,
        scene_blocks=blocks,pickup_species=[],drop_probability=0)))
    t.acquire();t.call('SetConfig',dict(mode='SPRINT'));baseline=t.identities()
    t.step(40);events=t.events()
    for actor in t.world['actors']:
        assert actor['health']<baseline[actor['actor_uuid']]['health']
        hits=[e for e in events if e['event_type']=='DAMAGE' and e['payload']['actor_uuid']==actor['actor_uuid']]
        assert any(e['payload']['damage_type']=='lava' for e in hits),(actor,hits)
    print('FOUR_R_SPECIES_RETAIN_LAVA_DAMAGE_PASS')
finally:t.close()

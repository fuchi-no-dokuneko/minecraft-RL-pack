from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','monster-attributes-native')
try:
    for health,damage,armor in [(20,3,2),(40,6,4)]:
        values=dict(max_health=health,attack_damage=damage,armor=armor)
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='z',species='zombie_r',x=.5,z=-12.5)],
            config=dict(species_attributes=dict(zombie_r=values),scene_blocks=cell(0,-13))))
        actor=t.actor('zombie_r');assert actor['health']==health and actor['max_health']==health
        for key,value in values.items():assert actor['attributes'][key]['base']==value
        row=next(e for e in t.entities() if e.get('actor',{}).get('actor_uuid')==actor['actor_uuid'])
        assert row['entity_type']=='minecraft:zombie'
        t.call('SetConfig',dict(species_attributes=dict(zombie_r=values)),code='RESET_REQUIRED')
    before=t.world.copy()
    for attributes in [dict(zombie_r=dict(max_health=0)),dict(unknown=dict(armor=1)),
                       dict(zombie_r=dict(armor=-1)),dict(zombie_r=dict(attack_damage='strong'))]:
        t.call('Reset',dict(config=dict(species_attributes=attributes)),code='CONFIG_INVALID')
        t.call('Observe')
        assert t.world['episode_id']==before['episode_id'] and t.world['actors']==before['actors']
    print('R_MONSTER_BASE_ATTRIBUTES_NATIVE_TYPE_AND_INVALID_CONFIG_PASS')
finally:t.close()

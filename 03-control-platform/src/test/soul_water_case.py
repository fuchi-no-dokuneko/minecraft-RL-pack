def reset(t,height=64.3):
    blocks=[dict(x=x,y=64,z=z,block='minecraft:stone') for x in range(-1,8) for z in (-13,-11)]
    blocks.extend([dict(x=-1,y=64,z=-12,block='minecraft:stone'),
        dict(x=0,y=64,z=-12,block='minecraft:water')])
    t.call('Reset',dict(scene='gameplay',seed=11,
        actors=[dict(key='witch',species='witch_r',x=-12.5,z=-12.5)],
        config=dict(pickup_species=[],scene_blocks=blocks,
            initial_soul_stones=[dict(x=.5,y=height,z=-11.5,count=5)])))
    t.acquire();t.call('SetConfig',dict(mode='SPRINT'))


def state(t):
    t.call('Observe');entities=[e for e in t.entities() if 'soul_count' in e]
    assert len(entities)==1 and t.world['ground_souls']==5,entities
    e=entities[0]
    return dict(tick=t.world['tick'],position=e['position'],motion=e['nbt']['Motion'],
        age=e['entity_age'],count=e['soul_count'],on_ground=e['nbt']['OnGround'])

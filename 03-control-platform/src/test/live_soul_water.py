from gameplay_probe import GameplayProbe

t=GameplayProbe('b','soul-water-native');positions=[]
try:
    for water in (False,True):
        blocks=[dict(x=x,y=64,z=z,block='minecraft:stone') for x in range(-1,8) for z in (-13,-11)]
        blocks.append(dict(x=-1,y=64,z=-12,block='minecraft:stone'))
        if water:blocks.append(dict(x=0,y=64,z=-12,block='minecraft:water'))
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=-12.5,z=-12.5)],
            config=dict(pickup_species=[],scene_blocks=blocks,
                initial_soul_stones=[dict(x=.5,y=64.3,z=-11.5,count=5)])))
        t.call('SetConfig',dict(mode='SPRINT'));t.step(100)
        orb=next(e for e in t.entities() if 'soul_count' in e)
        assert orb['soul_count']==5 and not orb['attraction']['eligible']
        positions.append(orb['position'])
    assert abs(positions[0][0]-.5)<1e-6
    assert positions[1][0]>positions[0][0]+.1,positions
    print('NATIVE_SOUL_ORB_WATER_ADVECTION_PASS',positions)
finally:t.close()

def reset(t):
    blocks=[]
    for center in (-6,6):
        for x in range(center-3,center+4):
            for z in range(-15,-8):
                for y in range(64,68):
                    wall=x in (center-3,center+3) or z in (-15,-9)
                    blocks.append(dict(x=x,y=y,z=z,block='minecraft:glass' if wall else 'minecraft:water'))
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-5.5,z=-11.5),
        dict(key='s',species='human_s',x=6.5,z=-11.5)],config=dict(scene_blocks=blocks)))
    return t.acquire('human_r')


def states(t):
    return {s:{k:t.actor(s)[k] for k in ('body','position','velocity','health','simulation_updates','food','saturation','exhaustion')}
        for s in ('human_r','human_s')}

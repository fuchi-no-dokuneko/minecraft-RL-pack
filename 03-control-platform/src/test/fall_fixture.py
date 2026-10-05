from boat_fixture import act


def reset(t,mode='SPRINT'):
    blocks=[dict(block='minecraft:air',x=x,y=y,z=-13) for x in (0,3) for y in range(59,63)]
    blocks += [dict(block='minecraft:oak_trapdoor',x=x,y=63,z=-13,properties=dict(half='top',open='false')) for x in (0,3)]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5),
        dict(key='s',species='human_s',x=3.5,z=-12.5)],config=dict(scene_blocks=blocks)))
    t.call('SetConfig',dict(mode=mode));frame=t.acquire('human_r');t.step(80)
    return frame


def open_door(t,frame,x):
    return t.step(1,[act(frame,'interact_block',x=x,y=63,z=-13,face='UP')])

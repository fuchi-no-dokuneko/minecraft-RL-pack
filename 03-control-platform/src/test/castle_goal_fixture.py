from boat_fixture import act

KINDS=('skeleton_r','zombie_r','witch_r','creeper_r')


def setup(t,kind):
    blocks=[dict(block='minecraft:glass',x=x,y=y,z=z) for x in (-1,1) for z in (-1,0,1) for y in (64,65,66)]
    blocks += [dict(block='minecraft:piston',x=0,y=64,z=-2,properties=dict(facing='south')),
        dict(block='minecraft:lever',x=1,y=64,z=-2,properties=dict(face='floor'))]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='target',species=kind,x=.5,z=-.5),dict(key='operator',species='human_r',x=2.5,z=-2.5)],
        config=dict(initial_potions=0,scene_blocks=blocks),stop_spec=dict(castle_success=True,tick_limit=100)))
    t.call('SetConfig',dict(mode='SPRINT'));return t.acquire('human_r')


def push(f):return act(f,'interact_block',x=1,y=64,z=-2,face='UP')


def inside(a):
    x,y,z=a['position'];return 0<=x<1 and 64<=y<66 and 0<=z<1

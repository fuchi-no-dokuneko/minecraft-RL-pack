import math


def walk_to(t,frame,entry):
    for _ in range(100):
        p=t.actor('human_r')['position'];dx=entry[0]-p[0];dz=entry[2]-p[2]
        length=math.hypot(dx,dz)
        if length<.2:break
        scale=min(1,length*.8)/length
        t.step(1,[dict(frame,move=dict(world_dx=dx*scale,world_dz=dz*scale))])


def return_home(t,frame,entry):
    walk_to(t,frame,entry);t.step(100,[frame])
    assert t.actor('human_r')['dimension_id']=='minecraft:overworld'


def item_region(position):
    x,y,z=map(math.floor,position)
    return dict(dimension_id='minecraft:the_nether',xmin=x-4,ymin=y-2,zmin=z-4,
        xmax=x+5,ymax=y+4,zmax=z+5)

import math


def return_portal(t,frame,target):
    t.step(10,[dict(frame,move=dict(world_dx=0,world_dz=-1))])
    t.step(20,[frame])
    assert t.actor('human_r')['body']['portal_cooldown']==0
    for _ in range(100):
        p=t.actor('human_r')['position'];dx=target[0]-p[0];dz=target[2]-p[2]
        length=math.hypot(dx,dz)
        if length<.2:break
        scale=min(1,length*.8)/length
        t.step(1,[dict(frame,move=dict(world_dx=dx*scale,world_dz=dz*scale))])
    t.step(100,[frame])

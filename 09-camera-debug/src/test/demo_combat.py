"""TNT through living targets and native Human S patrol."""
from demo_capture import Demo,operation
from weapon_probe import WeaponProbe,canonical
from patrol_fixture import PatrolWorld

t=Demo('tnt')
try:
    WeaponProbe.setup(t)
    t.view((-6,72,-9),(3,64,-7),actor=t.actor('human_r')['actor_uuid'],fov=60)
    t.begin();t.mark('Human R cannon; two living targets before a wall',3)
    t.animate(10,[dict(operation(t.frame,'fire_tnt'),look=dict(yaw=0,pitch=0))])
    proof=canonical(t.events(),t.world['actors'])
    assert proof['hits'][0]['kind']=='BLOCK'
    t.mark('Wall impact; damage credited to the actual shooter',5)
finally:t.finish()

t=Demo('patrol')
try:
    f=PatrolWorld.reset(t);t.call('SetConfig',dict(mode='SPRINT'))
    guard=t.actor('human_s')['actor_uuid']
    t.view((-15.5,71,-9.5),(-7.2,64,-10.5),actor=guard,fov=60)
    t.begin();t.mark('Human S waits for a patrol route',2)
    PatrolWorld.patrol(t,f)
    for _ in range(16):
        t.step(10);t.mark('Player body follows route and dwell ticks',.25)
    assert t.actor('human_s')['patrol']
    t.mark('Current waypoint, patrol state and body state',4)
finally:t.finish()

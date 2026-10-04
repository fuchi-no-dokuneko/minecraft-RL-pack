import time
from live_session import LiveWorld
from uat_recording import camera,ready,start,stop,cleanup

t=LiveWorld('a','mc188-uat-natural')
try:
    region=dict(dimension_id='minecraft:overworld',xmin=-2,xmax=2,ymin=64,ymax=68,zmin=-11,zmax=-9)
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='witness',species='human_r',x=10.5,z=-12.5)],
        config=dict(day_minutes=1,initial_potions=1,training_potions_enabled=False,
            spawn_regions=[dict(region_id='road',priority=0,region=region,multipliers={},cap=dict(witch_r=1))])))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(2400)
    t.call('SetConfig',dict(global_spawn_rate=dict(witch_r=1200),world_cap=dict(witch_r=1)))
    for _ in range(150):
        t.step(1)
        if any(a['species']=='witch_r' for a in t.world['actors']):break
    witch=t.actor();birth=t.world['tick'];x,y,z=witch['position'];lease=t.acquire()
    assert witch['skills']['next_refill_tick']==birth+1200
    camera(t,(x,y+3,z-4),(x,y+1.35,z),50)
    start('natural2');time.sleep(5)
    t.step(10);ready(t)
    assert t.actor()['skills']['potions']==dict(COMMAND=1,REVIVE=1,SUMMON=1)
    assert t.actor()['skills']['next_refill_tick']==birth+1200
    time.sleep(6);print('natural2',birth,birth+1200,stop('natural2'),flush=True)
finally:
    try:cleanup()
    finally:t.close()

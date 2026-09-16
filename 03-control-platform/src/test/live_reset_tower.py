import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','reset-tower')
try:
    stone=dict(item_id='minecraft:stone',count=24)
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],config=dict(initial_stock=[stone])))
    f=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=stone)))])
    positions=[]
    for i in range(20):
        t.step(4,[dict(f,move=dict(world_dx=0,world_dz=0,jump=True))])
        t.step(1,[dict(f,operation=dict(action_type='player_interact',args=dict(operation_id='interact_block',x=0,y=63+i,z=-13,face='UP')))])
        t.step(8)
        p=t.actor('human_r')['position'];positions.append(p)
        assert abs(p[1]-(65+i))<.000001,(i,p,t.actor('human_r')['inventory'])
    t.call('Reset')
    r=dict(dimension_id='minecraft:overworld',xmin=0,ymin=80,zmin=-13,xmax=1,ymax=85,zmax=-12)
    result=t.call('GetRegionSnapshot',dict(region=r,fields=['blocks']))
    Path('fan-out/reset-tower-result.json').write_text(json.dumps(dict(positions=positions,after=result),indent=2))
    assert all(row['state']['block_id']=='minecraft:air' for row in result['records']),result['records']
    print('NATIVE_PLAYER_TOWER_RESET_PASS',positions[-1])
finally:t.close()

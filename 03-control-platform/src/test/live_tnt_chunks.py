import json,sys
from pathlib import Path
from gameplay_probe import GameplayProbe

name=sys.argv[1] if len(sys.argv)>1 else 'b'
t=GameplayProbe(name,'tnt-chunks-'+name+'-trace');rows=[];out={}
gun=dict(item_id='mc:tnt_cannon',count=1)
try:
    for wall in (False,True):
        t.call('Reset',dict(scene='gameplay',config=dict(initial_stock=[gun],tnt_speed_blocks_per_tick=8,
            tnt_break_blocks=False,tnt_damage_scale=0,
            scene_blocks=[dict(x=100,y=65,z=-13,block='minecraft:stone' if wall else 'minecraft:air')]),
            actors=[dict(key='r',species='human_r',x=0,z=-12.5)]))
        f=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
        t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=gun)))])
        frames=[dict(f,look=dict(yaw=-90,pitch=0),operation=dict(action_type='fire_tnt',args={}))]
        states=[]
        for i in range(1,14):
            t.step(1,frames if i==1 else []);shots=t.world['tnt_projectiles']
            states.append(dict(tick=t.world['tick'],shots=shots,chunks=t.world['chunk_loading']))
            if i<13:
                assert len(shots)==1,(wall,i,shots)
                assert shots[0]['travelled']==8*i and abs(shots[0]['position'][0]-8*i)<1e-6
            else:assert not shots
        events=t.events();hits=[e for e in events if e['event_type']=='TNT_HIT']
        removed=[e for e in events if e['event_type']=='TNT_REMOVED']
        assert len(hits)==int(wall) and len(removed)==1
        assert removed[0]['payload']['travelled']==100
        assert removed[0]['payload']['reason']==('HIT' if wall else 'RANGE')
        if wall:assert hits[0]['payload']['position'][0]==100
        rows.append(dict(wall=wall,states=states,events=events));t.release_actors()
    out.update(status='PASS',world_uuid=t.world['world_uuid'],cases=rows)
    print('TNT_CHUNK_CROSSING_RANGE_ENDPOINT_PASS',name,flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),cases=rows);raise
finally:Path('fan-out/tnt-chunks-'+name+'-result.json').write_text(json.dumps(out,indent=2));t.close()

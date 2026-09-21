import json,sys
from pathlib import Path
import numpy as np
from resource_fixture import ResourceWorld,pose

t=ResourceWorld(sys.argv[1] if len(sys.argv)>1 else 'a','resource-isolation');rows=[]
camera=sys.argv[2] if len(sys.argv)>2 else 'train'
witch_pose=dict(pose(.5,65.45),fov=60)
try:
    actors=[dict(key=s,species=s,x=x,z=-12.5,yaw=180) for s,x in [('witch_r',.5),('human_r',3.5)]]
    block=dict(item_id='minecraft:diamond_block',count=1,components={})
    config=dict(day_minutes=600,initial_stock=[block],scene_blocks=[dict(x=-3,y=64,z=-12,block='minecraft:gold_block')])
    t.call('Reset',dict(scene='gameplay',actors=actors,config=config));t.call('SetConfig',dict(mode='SPRINT'))
    witch=t.acquire('witch_r');human=t.acquire('human_r')
    t.step(1,[dict(human,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=human['actor_uuid'],item=block)))])
    baseline=t.world['actors'];tick=t.world['tick']
    t.view(camera,'training',witch_pose);_,train0=t.image(camera,'train-before')
    for name,p in [('block',pose(-2.5,64.5)),('witch',witch_pose),('item',pose(3.5))]:
        pictures=[]
        for pack in ['vanilla','training']:
            view=t.view('uat',pack,p);rgb,frame=t.image('uat',name+'-'+pack);pictures.append(rgb)
            _,train=t.image(camera,'train-'+name+'-'+pack)
            assert train['resource_pack_id']=='training' and train['camera_pose']==train0['camera_pose']
            assert train['camera_id']==camera and train['shape']==[256,256,3]
            assert t.world['actors']==baseline and t.world['tick']==tick
            rows.append(dict(name=name,pack=pack,frame=frame,train_frame=train))
        changed=int(np.count_nonzero(np.any(pictures[0]!=pictures[1],axis=2)))
        assert changed>30,(name,changed)
        rows[-1]['changed_pixels']=changed
    t.view('uat','vanilla',mode='top_down',actor_uuid=witch['actor_uuid'])
    _,train=t.image(camera,'train-after-uat-topdown')
    assert train['camera_pose']==train0['camera_pose'] and train['resource_pack_id']=='training'
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',pose=pose(.5),resource_pack_id='missing'),code='RESOURCE_PACK_UNAVAILABLE')
    t.view('uat','vanilla',witch_pose)
    print('NATIVE_RESOURCE_ISOLATION_PASS',[(r['name'],r.get('changed_pixels')) for r in rows if 'changed_pixels' in r])
finally:
    Path('fan-out/resource-isolation-results.json').write_text(json.dumps(rows,indent=2));t.close()

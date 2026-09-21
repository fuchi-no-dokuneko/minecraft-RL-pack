import json
from pathlib import Path
from portal_fixture import PortalWorld
from resource_fixture import ResourceWorld
from portal_camera_return import return_portal

t=ResourceWorld('b','camera-dimensions-trace');out={}
try:
    frame=PortalWorld.prepare(t);r=t.actor('human_r');s=t.actor('human_s')
    t.view('train','training',mode='top_down',actor_uuid=s['actor_uuid'])
    t.view('uat','vanilla',mode='first_person',actor_uuid=r['actor_uuid'])
    t.step(100,[frame]);out['nether']=t.actor('human_r')
    assert out['nether']['dimension_id']=='minecraft:the_nether'
    rows=[]
    for camera,pack,a,dimension in [('uat','vanilla',r,'minecraft:the_nether'),
            ('train','training',s,'minecraft:overworld')]:
        t.view(camera,pack,mode='first_person',actor_uuid=a['actor_uuid'])
        _,image=t.image(camera,'dimension-'+camera)
        assert image['rendered_dimension']==image['dimension_id']==dimension
        assert {v['actor_uuid'] for v in image['human_appearance']}=={a['actor_uuid']}
        rows.append(image)
    assert rows[0]['tick']==rows[1]['tick']==100
    t.view('uat','vanilla',dict(x=-10.5,y=68,z=-15,yaw=0,pitch=50,fov=60),
        dimension_id='minecraft:overworld')
    _,fixed=t.image('uat','dimension-fixed-overworld')
    assert fixed['rendered_dimension']=='minecraft:overworld' and fixed['tick']==100
    t.view('uat','vanilla',mode='first_person',actor_uuid=r['actor_uuid'])
    return_portal(t,frame,out['nether']['position']);out['returned']=t.actor('human_r')
    assert out['returned']['dimension_id']=='minecraft:overworld'
    t.view('uat','vanilla',mode='first_person',actor_uuid=r['actor_uuid'])
    _,returned=t.image('uat','dimension-returned')
    assert returned['rendered_dimension']=='minecraft:overworld' and returned['tick']==t.world['tick']
    for k in ('actor_uuid','entity_uuid','life_index'):
        assert out['returned'][k]==r[k]
    out.update(status='PASS',split_frames=rows,fixed=fixed,return_frame=returned)
    print('NATIVE_DUAL_DIMENSION_CAMERA_FIXED_AND_RETURN_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/camera-dimensions-result.json').write_text(json.dumps(out,indent=2));t.close()

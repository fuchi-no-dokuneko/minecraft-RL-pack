import json
from pathlib import Path
import numpy as np
from resource_fixture import ResourceWorld

t=ResourceWorld('b','material-frames-trace');out={};before={};frames=[]
try:
    t.call('Reset',dict(scene='gameplay',seed=11))
    pose=dict(x=.5,y=85,z=-14.5,yaw=0,pitch=60,fov=65)
    for camera in ('uat','train'):
        t.view(camera,'vanilla',pose)
        before[camera],frame=t.image(camera,'material-before-'+camera);frames.append(frame)
    change=t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:gold_block'}))
    assert change['replaced']['minecraft:stone_bricks']>0
    differences={}
    for camera in ('uat','train'):
        rgb,frame=t.image(camera,'material-after-'+camera);frames.append(frame)
        changed=int(np.any(rgb!=before[camera],axis=2).sum());differences[camera]=changed
        assert changed>500,(camera,changed)
        assert frame['tick']==0 and frame['rendered_dimension']=='minecraft:overworld'
    out.update(status='PASS',change=change['replaced'],changed_pixels=differences,frames=frames)
    print('NATIVE_FROZEN_MATERIAL_TWO_RENDERERS_PASS',differences,flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),frames=frames);raise
finally:
    Path('fan-out/material-frames-result.json').write_text(json.dumps(out,indent=2));t.close()

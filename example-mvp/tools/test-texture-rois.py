"""Compare three visually identified object regions in actual native frames."""
import json,time
from pathlib import Path
from PIL import Image
import numpy as np

root=Path('evidence/render/cameras');frames=[];images=[]
for pack in ['baseline','training']:
    directory=root/f'follow-{pack}'
    metadata=max(directory.glob('frame-*.json'),key=lambda p:p.stat().st_mtime)
    frame=json.loads(metadata.read_text());frames.append(frame)
    source=directory/f"raw-{frame['frame_id']}.png"
    rgb=np.array(Image.open(source).convert('RGB'));assert rgb.shape==(480,640,3)
    images.append(rgb);frame['image']=str(source)
assert all(f['ready'] and f['captured_at_ns']>f['resource_loaded_at_ns'] for f in frames)
for key in ['episode_id','server_tick','actor_id','camera_id']:
    assert frames[0][key]==frames[1][key],key
regions={'stone_road':[160,430,460,468],'held_gun':[252,302,281,308],
 'monster_head':[302,215,332,244]};records={}
for name,(x0,y0,x1,y1) in regions.items():
    a,b=(v[y0:y1,x0:x1].astype(float) for v in images)
    changed=np.any(abs(a-b)>12,axis=2)
    magenta=(b[:,:,0]>1.5*b[:,:,1])&(b[:,:,2]>1.5*b[:,:,1])
    records[name]={'roi':[x0,y0,x1,y1],'changed_fraction':float(changed.mean()),
      'training_magenta_fraction':float(magenta.mean()),'baseline_mean_rgb':a.mean((0,1)).tolist(),
      'training_mean_rgb':b.mean((0,1)).tolist()}
    assert changed.mean()>.8 and magenta.mean()>.8,(name,records[name])
result={'pass':True,'method':'Original 640x480 PNG pixels; manually reviewed fixed ROIs',
 'frames':frames,'objects':records}
out=Path('evidence/render/object-rois.json');out.write_text(json.dumps(result,indent=2))
print(json.dumps({'pass':True,'objects':records,'evidence':str(out)}))

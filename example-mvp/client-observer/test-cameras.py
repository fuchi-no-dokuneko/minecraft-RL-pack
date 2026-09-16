"""Actual framebuffer, resource reload and camera experiments."""
import gzip,json
from pathlib import Path
import numpy as np
from lab.rpc import Client
from lab.observer import capture
from lab.render_metrics import sample,difference

c=Client();root=Path('evidence/render/cameras');root.mkdir(parents=True,exist_ok=True)
before=c.call('Observe');start=sample();records=[];images={}
for camera in ['fixed','top','follow']:
    for pack in ['baseline','training']:
        rgb,meta=capture(c,camera=camera,pack=pack,output=root/f'{camera}-{pack}')
        records.append(meta)
        if rgb is not None:
            images[camera,pack]=rgb
            meta['distinct_rgb_colors']=len(np.unique(rgb[32:].reshape(-1,3),axis=0))
after=c.call('Observe');results={'captures':records,'state_equal':before['data']==after['data'],
 'metrics':difference(start,sample()),'pixel_differences':{}}
for camera in ['fixed','top','follow']:
    if all((camera,p) in images for p in ['baseline','training']):
        a,b=(images[camera,p][32:].astype(int) for p in ['baseline','training'])
        results['pixel_differences'][camera]={'changed_pixels':int(np.any(a!=b,axis=2).sum()),'mean_abs':float(abs(a-b).mean())}
import time
with gzip.open(root/f'experiment-{time.time_ns()}.json.gz','wt') as stream:json.dump(results,stream)
print(json.dumps({k:v for k,v in results.items() if k!='captures'}));c.close()
assert all(x['ready'] for x in records),records
assert all(x.get('distinct_rgb_colors',0)>64 for x in records),'Known scene is occluded or missing'
assert results['state_equal']
assert all(v['changed_pixels']>0 for v in results['pixel_differences'].values())

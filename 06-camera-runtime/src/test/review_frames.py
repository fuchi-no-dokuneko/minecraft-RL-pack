"""Native two-worker content checks, plus actors beyond observer tracking range."""
import base64,json
from pathlib import Path
from PIL import Image,ImageChops,ImageStat
from live_session import LiveWorld
from mc_camera.relay import start
from review_renderers import AREA
from review_frame_warmup import warm

camera=dict(rgb=True,mode='fixed',resource_pack_id='vanilla',
    pose=dict(x=.5,y=70,z=-15.5,yaw=0,pitch=35,fov=60))
workers=[start(AREA/name/'data/frames','https://127.0.0.1:18443') for name in ('fixa','fixb')]
t=LiveWorld('a','review-frames');results=[]

def capture(name,label):
    result=t.call('Observe',dict(observation=dict(camera,camera_id=name)))
    frame=result['frame'];obs=result['observation']
    for key in ('world_uuid','incarnation','episode_id','tick','snapshot_id'):assert frame[key]==obs[key],key
    assert frame['captured_ns']>frame['resource_ready_ns']
    assert frame['shape']==[256,256,3] and frame['dtype']=='uint8'
    image=Image.frombytes('RGB',(256,256),base64.b64decode(frame['rgb']))
    image.save(AREA/name/(label+'.png'))
    updates=frame.get('chunk_updates',[])
    results.append(dict(camera=name,case=label,frame_id=frame['frame_id'],tick=frame['tick'],
        snapshot_id=frame['snapshot_id'],updates=updates))
    return image,updates

def delta(a,b):return sum(ImageStat.Stat(ImageChops.difference(a,b)).mean)/3

try:
    region=dict(dimension_id='minecraft:overworld',xmin=-48,xmax=48,zmin=-48,zmax=48,ymin=64,ymax=96)
    actors=[dict(key=k,species='witch_r',x=x,z=-10.5) for k,x in [('near',.5),('far',40.5)]]
    t.call('Reset',dict(scene='gameplay',actors=actors,config=dict(world_region=region,initial_potions=0)))
    for name in ('fixa','fixb'):t.call('SetCamera',dict(camera,camera_id=name))
    warm(t,camera,('fixa','fixb'))
    previous={name:capture(name,'far-baseline')[0] for name in ('fixa','fixb')}
    source='minecraft:stone_bricks'
    for index,target in enumerate(('minecraft:gold_block','minecraft:blue_wool','minecraft:stone_bricks')):
        t.call('ReplaceMaterials',dict(mapping={source:target}));images={};updates={}
        for name in (('fixa','fixb') if index%2==0 else ('fixb','fixa')):
            images[name],updates[name]=capture(name,'material-'+str(index))
            assert delta(previous[name],images[name])>1,('unchanged pixels',name)
            assert updates[name],('missing chunk synchronization',name)
        assert updates['fixa']==updates['fixb'],updates
        assert delta(images['fixa'],images['fixb'])<3,'workers show different scenes'
        previous=images;source=target
    print('NATIVE_FAR_ACTOR_TWO_WORKER_CONTENT_FENCE_PASS',flush=True)
finally:
    t.close()
    for stop,thread in workers:stop.set();thread.join(6)
    Path('fan-out/review-frame-results.json').write_text(json.dumps(results,indent=2))

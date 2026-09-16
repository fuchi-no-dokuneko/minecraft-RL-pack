import gzip,json,time
from pathlib import Path
import numpy as np
from lab.rpc import Client
from lab.observer import capture
from lab.frames import FrameGate

c=Client();root=Path('evidence/render/probe')/str(time.time_ns());root.mkdir(parents=True)
scene=c.call('InitScenario',data={'seed':712367});assert scene['ok']
assert c.call('Fixture',data={'op':'moving_probe','x':7,'blue':False})['ok']
before,m0=capture(c,camera='top',output=root/'before');assert m0['ready'],m0
script=c.call('Fixture',data={'op':'script','ticks':1,'entries':[{'at':0,'kind':'probe','x':8,'blue':True}]});assert script['ok']
step=c.call('Step',expected_tick=m0['server_tick'],ticks=1);assert step['ok'],step
region=c.call('GetRegionSnapshot',expected_tick=step['tick'],data={'min':[7,-60,2],'max':[8,-60,2]})
assert region['ok'] and [b['id'] for b in region['data']['blocks']]==['minecraft:air','minecraft:blue_concrete']
after,m1=capture(c,camera='top',output=root/'after');assert m1['ready'],m1
assert m1['server_tick']==m0['server_tick']+1==region['tick']
def color_center(rgb,channel):
    a=rgb.astype(float);primary=a[:,:,channel]
    mask=(primary>15)&(primary>2*a[:,:,(channel+1)%3])&(primary>2*a[:,:,(channel+2)%3])
    mask[:32]=False;ys,xs=np.where(mask)
    assert len(xs)>=2,{'pixels':len(xs),'channel':channel}
    return [float(xs.mean()),float(ys.mean())],len(xs)
red,red_pixels=color_center(before,0);blue,blue_pixels=color_center(after,2)
assert blue[0]<red[0]-1,{'red':red,'blue':blue}
gate=FrameGate(m1['episode_id'],'human',m1['server_tick'],m1['resource_hash'],loaded_at_ns=m1['resource_loaded_at_ns'])
try:gate.accept(before,m0);raise AssertionError('OLD_FRAME_ACCEPTED')
except ValueError as e:assert str(e)=='FRAME_MISMATCH:server_tick'
result={'pass':True,'red_center':red,'blue_center':blue,'red_pixels':red_pixels,'blue_pixels':blue_pixels,
 'before':m0,'after':m1,'snapshot':region,'step':step}
with gzip.open(root/'result.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'pass':True,'red_center':red,'blue_center':blue,'server_tick':m1['server_tick'],'evidence':str(root)}));c.close()

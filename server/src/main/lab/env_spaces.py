import numpy as np
from gymnasium import spaces

ACTIONS=['wait','forward','backward','left','right','attack','shoot','summon']
OBSERVATION=spaces.Dict({
 'observation':spaces.Box(-100000,100000,(8,),np.float32),
 'action_mask':spaces.MultiBinary(8)})

def observe(actor,tick=0,actors=None):
    a=actor or {}
    mask=np.ones(8,dtype=np.int8)
    if not actor:mask[1:]=0
    if a.get('ammo',0)<=0:mask[6]=0
    if 'summon' not in a.get('abilities',[]):mask[7]=0
    if tick<a.get('ability_ready',0):mask[7]=0
    if tick<a.get('shoot_ready',0):mask[5:7]=0
    if 'shoot' not in a.get('abilities',[]):mask[6]=0
    targets=[t for t in (actors or {}).values() if t['faction']!=a.get('faction')]
    for index,limit in [(5,3),(6,16)]:
        if not any(sum((a.get(k,0)-t[k])**2 for k in ['x','y','z'])<=limit**2 for t in targets):mask[index]=0
    values=[a.get(k,0) for k in ('x','y','z','health','ammo','durability','resources','mature')]
    return {'observation':np.array(values,dtype=np.float32),'action_mask':mask}

def action(index,actor,actors):
    if index==0:return None
    if 1<=index<=4:
        dx,dz=[(0,-1),(0,1),(-1,0),(1,0)][index-1]
        return {'kind':'move','dx':dx,'dz':dz}
    if index==7:return {'kind':'ability','ability':'summon'}
    targets=[a for a in actors.values() if a['faction']!=actor['faction']]
    if not targets:return None
    target=min(targets,key=lambda a:(a['x']-actor['x'])**2+(a['z']-actor['z'])**2)
    return {'kind':'attack' if index==5 else 'shoot','target_id':target['actor_id']}

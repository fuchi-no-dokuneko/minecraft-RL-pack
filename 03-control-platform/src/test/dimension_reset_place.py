import math


def place(t,frame):
    actor=t.actor('human_r');x,y,z=map(math.floor,actor['position'])
    region=dict(dimension_id=actor['dimension_id'],xmin=x-2,ymin=y-1,zmin=z-2,xmax=x+3,ymax=y+1,zmax=z+3)
    page=t.call('GetRegionSnapshot',dict(region=region,fields=['blocks'],required_fields=['blocks']))
    blocks={tuple(r['position']):r['state']['block_id'] for r in page['records']}
    floors={'minecraft:obsidian','minecraft:netherrack','minecraft:blackstone','minecraft:basalt'}
    candidates=[p for p,b in blocks.items() if p[1]==y and b=='minecraft:air'
        and blocks.get((p[0],y-1,p[2])) in floors and (p[0],p[2])!=(x,z)]
    attempts=[]
    for bx,by,bz in sorted(candidates,key=lambda p:(math.dist(p,actor['position']),p)):
        tick=t.world['tick']
        args=dict(operation_id='interact_block',x=bx,y=by-1,z=bz,face='UP')
        try:t.step(1,[dict(frame,operation=dict(action_type='player_interact',args=args))])
        except AssertionError as error:
            result=error.args[0]
            if not isinstance(result,dict) or result.get('code')!='OUT_OF_RANGE':raise
            assert result['actual_ticks']==0 and t.world['tick']==tick
            attempts.append(dict(target=[bx,by,bz],code='OUT_OF_RANGE'));continue
        box=dict(dimension_id=actor['dimension_id'],xmin=bx,ymin=by,zmin=bz,xmax=bx+1,ymax=by+1,zmax=bz+1)
        attempts.append(dict(target=[bx,by,bz],code='OK'))
        return box,dict(actor=actor,target=[bx,by,bz],before=blocks[(bx,by,bz)],placement_attempts=attempts)
    raise AssertionError(('NO_VISIBLE_PLACEMENT',actor['position'],attempts))

"""Real multi-actor batches, including preflight rejection and replay."""
from copy import deepcopy
from uuid import uuid4
from live_session import LiveWorld


def acquire(t):
    frames=[]
    for actor in t.world['actors']:
        lease=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='review'))
        frame=dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease['actor_session_id'])
        t.leases.append(frame);frames.append(frame)
    return frames


def operation(frame,kind,**args):
    return dict(frame,operation=dict(action_type=kind,args=args))


def reset(t,actors,**config):
    t.release_actors()
    t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=config))
    return acquire(t)


def torch(t):
    actors=[dict(key=k,species='human_r',x=x,z=-12.5) for k,x in [('a',-.5),('b',1.5)]]
    frames=reset(t,actors,scene_blocks=[dict(block='minecraft:torch',x=0,y=64,z=-11)])
    frames=[operation(f,'player_interact',operation_id='break_start',x=0,y=64,z=-11,face='NORTH') for f in frames]
    invalid=deepcopy(frames);invalid[1]['operation']['args']['x']=100
    denied=t.step(1,invalid,code='OUT_OF_RANGE')
    assert denied['actual_ticks']==0 and t.world['tick']==0
    request=str(uuid4());args=dict(expected_tick=0,n_ticks=1,actions=frames)
    result=t.call('Step',args,request_id=request)
    assert result['actual_ticks']==1
    assert [a['code'] for a in result['action_results']]==['OK','OUT_OF_RANGE'],result
    for _ in range(3):assert t.call('Step',args,request_id=request)==result
    t.call('Observe');assert t.world['tick']==1
    t.step(1);assert t.world['tick']==2


if __name__=='__main__':
    t=LiveWorld('a','review-actions')
    try:
        torch(t)
        from review_economy_conflicts import checks
        checks(t,reset,operation)
        print('ACTION_PREFLIGHT_COMMIT_CONFLICT_REPLAY_PASS',flush=True)
    finally:t.close()

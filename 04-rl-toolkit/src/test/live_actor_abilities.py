import json
from pathlib import Path
from actor_env_probe import Probe,task

actions=[{}]+[dict(operation=dict(action_type='cast_potion',args=dict(
    potion_kind=kind,launch_direction=dict(x=.8,y=-.6,z=0)))) for kind in ('COMMAND','REVIVE','SUMMON')]
env=Probe(task('witch_r',actions),'actor-env-abilities');out=dict(cases=[])
try:
    for kind,index in [('COMMAND',1),('REVIVE',2),('SUMMON',3)]:
        actors=[dict(key='caster',species='witch_r',x=-4.5,z=-14),
            dict(key='target',species='zombie_r',x=.5,z=-12.5,dead=kind=='REVIVE')]
        env.reset(seed=11,options=dict(actors=actors,config=dict(initial_potions=1,pickup_species=[])))
        obs,_,terminated,truncated,info=env.step(index)
        assert env.observation_space.contains(obs) and not terminated and not truncated
        events=env._call('GetEvents')['events']
        thrown=[e for e in events if e['event_type']=='POTION_THROW']
        hit=[e for e in events if e['event_type']=='POTION_HIT']
        assert len(thrown)==len(hit)==1
        assert thrown[0]['payload']['request_id']==env.last_transition['request_id']
        actor=next(a for a in env.world['actors'] if a['actor_uuid']==env.actor)
        assert actor['skills']['potions'][kind]==0
        if kind=='REVIVE':assert env.world['actors'][1]['life_index']==2
        if kind=='SUMMON':assert len(env.world['actors'])==5
        if kind=='COMMAND':assert env.world['actors'][1]['skills']['command_until']>20
        before=env.world['tick']
        try:env.step(index)
        except RuntimeError as error:assert 'INSUFFICIENT_RESOURCE' in str(error)
        else:raise AssertionError('empty potion accepted')
        assert env.last_transition is None and env.world['tick']==before
        out['cases'].append(dict(kind=kind,events=events,observation=obs.tolist(),tick=before))
    out['status']='PASS';print('NATIVE_GYM_COMMAND_REVIVE_SUMMON_AND_REJECTION_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:env.close();Path('fan-out/actor-abilities-result.json').write_text(json.dumps(out,indent=2))

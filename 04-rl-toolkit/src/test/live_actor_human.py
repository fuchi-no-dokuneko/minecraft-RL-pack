import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('03-control-platform/src/test').resolve()))
from live_session import LiveWorld
from actor_env_probe import Probe,task

actors=[dict(key='controlled',species='human_r',x=-8,z=-12,souls=5)]
t=LiveWorld('a','actor-human-identity')
try:
    t.call('Reset',dict(scene='gameplay',actors=actors));actor=t.actor('human_r')['actor_uuid']
finally:t.close()
gun=dict(item_id='mc:tnt_cannon',count=1)
actions=[{},dict(operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=actor,item=gun))),
    dict(look=dict(yaw=0,pitch=-90),operation=dict(action_type='fire_tnt',args={})),
    dict(operation=dict(action_type='drop_souls',args=dict(amount=1)))]
definition=task('human_r',actions,1);env=Probe(definition,'actor-env-human-actions');out={}
try:
    env.reset(seed=11,options=dict(actors=actors,config=dict(initial_stock=[gun],pickup_species=[])))
    for action in (1,2,3):
        obs,*_=env.step(action);assert env.observation_space.contains(obs)
    current=next(a for a in env.world['actors'] if a['actor_uuid']==actor)
    assert current['skills']['soul_balance']==4 and env.world['ground_souls']==1
    assert len(env.world['tnt_projectiles'])==1
    out['actions']=env._call('GetEvents')['events'];old_lease=env.actor_session
    before=env.world['tick'];ticket=env.handoff('deployed-human');out['ticket']=ticket
    env=Probe(definition,'actor-env-human-resume')
    obs,info=env.resume_episode(actor,ticket['actor_session_id'],episode_id=ticket['episode_id'],seed=11)
    assert info['tick']==before and env.observation_space.contains(obs)
    old=env.client.call(env.world,'Step',dict(expected_tick=before,n_ticks=1,
        actions=[dict(actor_uuid=actor,actor_session_id=old_lease)]),env.session)
    assert old['code']=='CONTROL_CONFLICT';out['old_session']=old
    env.step(0);assert env.world['tick']==before+1 and env.world['episode_id']==ticket['episode_id']
    out.update(status='PASS',resumed=env.last_transition);print('NATIVE_GYM_HUMAN_STORAGE_TNT_SOULS_HANDOFF_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:env.close();Path('fan-out/actor-human-result.json').write_text(json.dumps(out,indent=2))

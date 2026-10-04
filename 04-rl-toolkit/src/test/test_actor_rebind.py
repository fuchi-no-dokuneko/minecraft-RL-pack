from types import SimpleNamespace as NS
from mc_rl.actor_lease import bind
from mc_rl.steps import advance


def test_reset_actor_change_acquires_new_session_and_updates_heartbeat_list():
    leases=[dict(actor_uuid='old',actor_session_id='revoked')];calls=[]
    def call(method,args):
        calls.append((method,args))
        return dict(actor_session_id='fresh')
    env=NS(world=dict(actors=[dict(actor_uuid='new',actor_session_id='')]),
        job_id='j',leases=leases,_call=call)
    bind(env)
    assert env.actor=='new' and env.actor_session=='fresh'
    assert env.leases is leases and leases==[dict(actor_uuid='new',actor_session_id='fresh')]
    assert [m for m,a in calls]==['AcquireActor']


def test_direct_gym_step_info_preserves_transition_identity():
    identity=dict(world_uuid='w',incarnation=3,episode_id='e',job_id='j')
    result=dict(tick_start=0,tick_end=10,actual_ticks=10,end_reason='',reward_terms={},
        new_cells=0,reward=0,terminated=False,truncated=False)
    env=NS(world=dict(tick=0),reset_seed=11,_call=lambda *x:result,
        identity=lambda:identity,observation=lambda:[0])
    info=advance(env,{},10)[4]
    assert all(info[k]==v for k,v in identity.items())
    assert info['episode_seed']==11

from copy import deepcopy
from types import SimpleNamespace
import pytest
from mc_debug.api import snapshot
from mc_platform.tasks import TaskEvaluator


def fixture():
    info=dict(world_uuid='w',incarnation=2,episode_id='e',tick=10,
              actors=[dict(actor_uuid='a',skills=dict(soul_balance=7))],visited_cells=[[0,0]])
    world=SimpleNamespace(world_uuid='w',info=info)
    registry=SimpleNamespace(get=lambda _:world,listing=lambda:[deepcopy(info)])
    sessions=SimpleNamespace(actors={},environments={})
    task=TaskEvaluator();task.reset(info)
    control=SimpleNamespace(sessions=sessions,evaluators={'w':task})
    return info,registry,control,task


def test_read_is_detached_and_does_not_evaluate_or_acquire():
    info,registry,control,task=fixture();before=deepcopy(info)
    result=snapshot(registry,control,'w',2,'e',10)
    assert result['code']=='OK' and result['reward']['cumulative']==0
    result['observation']['actors'][0]['skills']['soul_balance']=999
    assert info==before and task.reward_steps==0
    assert not control.sessions.actors and not control.sessions.environments


def test_disconnected_world_is_explicitly_unavailable():
    from mc_contracts.errors import DomainError
    _,registry,control,_=fixture()
    def unavailable(_):raise DomainError('WORLD_UNAVAILABLE')
    registry.get=unavailable
    assert snapshot(registry,control,'w',2,'e',10)['code']=='WORLD_UNAVAILABLE'


@pytest.mark.parametrize('inc,episode,tick',[(1,'e',10),(2,'old',10),(2,'e',9)])
def test_mismatched_view_never_exposes_snapshot(inc,episode,tick):
    _,registry,control,_=fixture()
    result=snapshot(registry,control,'w',inc,episode,tick)
    assert result['code']=='DEBUG_VIEW_PENDING' and 'observation' not in result


def test_reward_total_resets_and_is_not_invented_after_new_episode():
    info,registry,control,task=fixture()
    step=dict(observation=dict(info,visited_cells=[[0,0],[1,0],[2,0],[3,0]]))
    assert task.evaluate(step)['reward']==.03
    assert task.evaluate(dict(step,end_reason='SUCCESS'))['reward']==20
    task.evaluate(dict(step,end_reason='SUCCESS'))
    assert task.total_reward==pytest.approx(20.03)
    assert snapshot(registry,control,'w',2,'e',10)['reward']['steps']==3
    info['episode_id']='next'
    assert not snapshot(registry,control,'w',2,'next',10)['reward']['available']
    task.reset(info)
    assert task.total_reward==0 and task.reward_steps==0 and task.last_reward is None

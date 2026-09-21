from types import SimpleNamespace
import pytest
from pydantic import ValidationError
from mc_contracts.errors import DomainError
from mc_contracts.task import TaskDefinition
from mc_platform.task_reset import prepare
from mc_platform.tasks import TaskEvaluator


def test_task_reset_retention_scene_defaults_and_conflict():
    old=dict(exploration=.5,success=3,stop_spec=dict(tick_limit=7))
    world=SimpleNamespace(info=dict(task_definition=old))
    assert prepare(world,{})['task_definition']==old
    assert prepare(world,dict(scene='castle_smoke'))['task_definition']['exploration']==.01
    assert prepare(world,dict(stop_spec={}))['task_definition']['stop_spec']=={}
    with pytest.raises(DomainError):
        prepare(world,dict(task_definition=old,stop_spec=dict(tick_limit=8)))


@pytest.mark.parametrize('value',[
    dict(exploration='1'),dict(success=float('nan')),dict(unknown=1),
    dict(stop_spec=dict(tick_limit=1.5)),dict(stop_spec=dict(tick_limit=True)),
    dict(stop_spec=dict(tick_limit=2**63)),dict(stop_spec=dict(actor_uuid='bad')),
    dict(stop_spec=dict(unknown=True))])
def test_invalid_task_rejected(value):
    with pytest.raises(ValidationError):TaskDefinition.model_validate(value)


def test_episode_change_reloads_reward_without_old_visits():
    task=TaskEvaluator()
    obs=dict(world_uuid='w',incarnation=1,episode_id='a',visited_cells=[[0,0]],
        task_definition=dict(exploration=.5,success=3))
    task.synchronize(obs)
    step=dict(observation=dict(visited_cells=[[0,0],[1,0],[2,0]]),end_reason='SUCCESS')
    assert task.evaluate(step)['reward']==4
    task.synchronize(obs)
    assert task.evaluate(step)['reward']==0
    obs.update(episode_id='b',task_definition=dict(exploration=2,success=10))
    task.synchronize(obs)
    assert task.evaluate(step)['reward']==14

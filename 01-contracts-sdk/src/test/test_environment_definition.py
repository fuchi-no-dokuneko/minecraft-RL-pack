import pytest
from pydantic import ValidationError
from mc_contracts.task import TaskDefinition


def task(**changes):
    return dict(environment=dict(actor_kind='witch_r',observation_fields=['x','health','revive'],
        actions=[{},dict(operation=dict(action_type='cast_potion',args=dict(
            potion_kind='REVIVE',launch_direction=dict(x=0,y=-1,z=0))))],**changes))


def test_task_action_mapping_preserves_zero_look_and_movement_flags():
    data=task(step_ticks=1)
    data['environment']['actions'][0]=dict(move=dict(world_dx=0,world_dz=1,jump=True),look=dict(yaw=0,pitch=0))
    parsed=TaskDefinition.model_validate(data)
    restored=TaskDefinition.model_validate(parsed.model_dump(mode='json',exclude_none=True))
    assert restored==parsed
    assert restored.environment.actions[0].move.jump
    assert restored.environment.actions[0].look.yaw==0


@pytest.mark.parametrize('key,value',[('actor_kind','human_s'),('step_ticks',0),('step_ticks',1.5),
    ('actions',[]),('observation_fields',['password']),('observation_fields',[])])
def test_reject_invalid_environment_declarations(key,value):
    data=task();data['environment'][key]=value
    with pytest.raises(ValidationError):TaskDefinition.model_validate(data)

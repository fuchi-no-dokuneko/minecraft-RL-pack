from typing import Literal
from pydantic import Field
from .models import Strict,Move,Look,Operation

ActorField=Literal['x','y','z','vx','vy','vz','health','max_health','souls','command','revive','summon']


class ActionTemplate(Strict):
    move: Move | None = None
    look: Look | None = None
    operation: Operation | None = None


class EnvironmentDefinition(Strict):
    scene: Literal['gameplay','castle_smoke'] = 'gameplay'
    actor_kind: Literal['witch_r','human_r']
    step_ticks: int = Field(default=10,strict=True,ge=1,le=10000)
    observation_fields: list[ActorField] = Field(min_length=1)
    actions: list[ActionTemplate] = Field(min_length=1)

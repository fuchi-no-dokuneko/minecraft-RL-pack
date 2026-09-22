from typing import Literal
from pydantic import Field
from mc_contracts.models import Strict, Move, Look, Operation


class Choice(Strict):
    name: str = Field(min_length=1, max_length=64)
    description: str = Field(min_length=1)
    move: Move | None = None
    look: Look | None = None
    operation: Operation | None = None


class Decision(Strict):
    world_uuid: str
    incarnation: int = Field(ge=1)
    episode_id: str
    actor_uuid: str
    actor_session_id: str
    env_session_id: str
    request_id: str = Field(min_length=1, max_length=128)
    expected_tick: int = Field(ge=0)
    n_ticks: int = Field(default=10, ge=1, le=10000)
    instructions: str = Field(min_length=1)
    state_format: Literal['json', 'text'] = 'json'
    choices: list[Choice] | None = Field(default=None, min_length=1, max_length=255)


class AdapterError(Exception):
    def __init__(self, code, **details):
        self.result=dict(code=code, **details)
        super().__init__(code)

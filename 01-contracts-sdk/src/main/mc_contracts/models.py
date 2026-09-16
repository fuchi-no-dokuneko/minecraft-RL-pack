from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class Move(Strict):
    world_dx: float = 0
    world_dz: float = 0
    jump: bool = False
    sprint: bool = False
    sneak: bool = False

    @model_validator(mode="after")
    def length(self):
        if self.world_dx ** 2 + self.world_dz ** 2 > 1.000000001:
            raise ValueError("horizontal input length exceeds one")
        return self


class Look(Strict):
    yaw: float
    pitch: float = Field(ge=-90, le=90)


class Operation(Strict):
    action_type: str
    args: dict = Field(default_factory=dict)


class ActionFrame(Strict):
    actor_uuid: str
    actor_session_id: str
    move: Move | None = None
    look: Look | None = None
    operation: Operation | None = None


class Request(Strict):
    request_id: str = Field(min_length=1, max_length=128)
    world_uuid: str
    incarnation: int = Field(ge=1)
    episode_id: str
    env_session_id: str = ""
    args: dict = Field(default_factory=dict)


class Step(Strict):
    expected_tick: int = Field(ge=0)
    n_ticks: int = Field(ge=1, le=10000)
    actions: list[ActionFrame] = Field(default_factory=list)
    observation: dict = Field(default_factory=dict)


class Act(Strict):
    frame: ActionFrame
    duration_ticks: int = Field(ge=1, le=10000)


class Port(Strict):
    port: int = Field(ge=1024, le=65535)
    purpose: str
    policy: Literal["local", "standard", "public"] = "public"
    enable_whitelist: bool = False
    whitelist: str = ""

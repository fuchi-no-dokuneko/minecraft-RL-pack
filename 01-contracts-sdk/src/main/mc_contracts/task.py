from uuid import UUID
from pydantic import Field
from .models import Strict
from .environment import EnvironmentDefinition


class StopSpec(Strict):
    tick_limit: int | None = Field(default=None,strict=True,ge=1,le=2**63-1)
    castle_success: bool | None = Field(default=None,strict=True)
    actor_uuid: UUID | None = None


class TaskDefinition(Strict):
    exploration: float = Field(default=.01,strict=True)
    success: float = Field(default=20,strict=True)
    stop_spec: StopSpec = Field(default_factory=StopSpec)
    environment: EnvironmentDefinition | None = None

import asyncio
from uuid import UUID, uuid5
from pydantic import Field, model_validator
from mc_contracts.models import Strict, Request


class Target(Strict):
    world_uuid: str
    incarnation: int = Field(ge=1)
    episode_id: str
    env_session_id: str = ""


class Broadcast(Strict):
    broadcast_id: str = Field(min_length=1,max_length=128)
    targets: list[Target] = Field(min_length=1,max_length=30)
    changes: dict

    @model_validator(mode="after")
    def unique_worlds(self):
        if len({t.world_uuid for t in self.targets})!=len(self.targets):
            raise ValueError("duplicate world target")
        return self


def install(app,control):
    @app.post("/api/broadcasts")
    async def broadcast(request: Broadcast):
        async def apply(target):
            key=str(uuid5(UUID("754ab3b0-3fd4-4db6-a608-aa69b6949f3b"),
                          request.broadcast_id+":"+target.world_uuid))
            command=Request(**target.model_dump(),request_id=key,args=request.changes)
            result=await control.call(command,"SetConfig")
            settings=result.get("observation",{}).get("effective_config",{})
            return dict(world_uuid=target.world_uuid,request_id=key,code=result["code"],
                applied_tick=result.get("applied_tick"),
                effective_values={k:settings[k] for k in request.changes if k in settings},
                reason=result.get("reason"))
        results=await asyncio.gather(*(apply(target) for target in request.targets))
        return dict(broadcast_id=request.broadcast_id,results=results)

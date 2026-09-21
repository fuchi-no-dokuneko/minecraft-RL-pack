import asyncio
from typing import Literal
from pydantic import BaseModel, Field,ConfigDict


class Provision(BaseModel):
    model_config=ConfigDict(extra='forbid')
    name: str
    port: int = Field(ge=1024, le=65535)
    composition: Literal["full","control"] = "full"
    force: bool = Field(default=False,strict=True)
    view_distance: int | None = Field(default=None,strict=True,ge=2,le=32)
    simulation_distance: int | None = Field(default=None,strict=True,ge=2,le=32)


def install(app, manager):
    @app.post("/api/instances")
    async def provision(request: Provision):
        settings=request.model_dump(include={'view_distance','simulation_distance'},exclude_none=True)
        return await asyncio.to_thread(manager.start, request.name, request.port,request.composition,settings,request.force)

    @app.get("/api/instances/{name}")
    async def status(name: str):
        return manager.status(name)

    @app.delete("/api/instances/{name}")
    async def stop(name: str):
        return await asyncio.to_thread(manager.stop, name)

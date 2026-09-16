import asyncio
from pydantic import BaseModel, Field


class Provision(BaseModel):
    name: str
    port: int = Field(ge=1024, le=65535)


def install(app, manager):
    @app.post("/api/instances")
    async def provision(request: Provision):
        return await asyncio.to_thread(manager.start, request.name, request.port)

    @app.get("/api/instances/{name}")
    async def status(name: str):
        return manager.status(name)

    @app.delete("/api/instances/{name}")
    async def stop(name: str):
        return await asyncio.to_thread(manager.stop, name)

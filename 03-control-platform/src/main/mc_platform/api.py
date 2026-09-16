import asyncio
import json
from fastapi import FastAPI, Request as HttpRequest
from fastapi.responses import JSONResponse, StreamingResponse
from mc_contracts.models import Request
from mc_contracts.errors import DomainError


def application(registry, control, manager=None):
    app = FastAPI(title="Minecraft control")

    @app.exception_handler(DomainError)
    async def error(_, exc):
        return JSONResponse(exc.result(), status_code=409)

    @app.get("/api/worlds")
    async def worlds():
        return {"worlds": registry.listing()}

    @app.post("/api/worlds/{world_uuid}/{operation}")
    async def operate(world_uuid: str, operation: str, request: Request):
        if world_uuid != request.world_uuid:
            raise DomainError("CONFIG_INVALID", field="world_uuid")
        try:
            return await asyncio.wait_for(control.call(request, operation), timeout=10)
        except TimeoutError:
            return JSONResponse({"code": "RUNNING", "request_id": request.request_id}, 202)

    @app.get("/api/operations/{world_uuid}/{request_id}")
    async def operation(world_uuid: str, request_id: str):
        tasks = [task for (world, _, key), task in control.requests.items()
                 if world == world_uuid and key == request_id]
        if tasks:
            task = tasks[-1]
            if not task.done():
                return {"status": "RUNNING"}
            if task.cancelled() or task.exception():
                return {"status": "OUTCOME_UNKNOWN"}
            return {"status": "COMPLETED", "result": task.result()}
        return control.router.operation(world_uuid, request_id)

    @app.get("/api/events")
    async def events(request: HttpRequest, cursor: int = 0):
        cursor = int(request.headers.get("last-event-id", cursor))

        async def stream():
            nonlocal cursor
            while not await request.is_disconnected():
                for event in registry.events[cursor:]:
                    cursor += 1
                    yield f'id: {cursor}\ndata: {json.dumps(event)}\n\n'
                yield ": heartbeat\n\n"
                await asyncio.sleep(0.25)
        return StreamingResponse(stream(), media_type="text/event-stream")

    if manager:
        from .instance_api import install
        install(app, manager)
    return app

import asyncio
import json
from fastapi import FastAPI, Request as HttpRequest
from fastapi.responses import JSONResponse, StreamingResponse
from mc_contracts.models import Request
from mc_contracts.errors import DomainError
from .world_views import listing
from .history_io import history_io


def application(registry, control, manager=None):
    app = FastAPI(title="Minecraft control")
    registry.episodes.install(app)

    @app.exception_handler(DomainError)
    async def error(_, exc):
        return JSONResponse(exc.result(), status_code=409)

    @app.get("/api/worlds")
    async def worlds():
        return JSONResponse({"worlds": listing(registry,control.sessions)})

    @app.post("/api/frames")
    async def frame_ready(frame: dict):
        world=registry.get(frame.get("world_uuid"))
        if frame.get("incarnation")!=world.incarnation or frame.get("episode_id")!=world.info.get("episode_id") or frame.get("tick",-1)<world.info.get("tick",0):
            raise DomainError("OBSERVATION_UNAVAILABLE",reason="stale frame")
        return await control.frames.receive(frame)

    @app.post("/api/worlds/{world_uuid}/{operation}")
    async def operate(world_uuid: str, operation: str, request: Request):
        if world_uuid != request.world_uuid:
            raise DomainError("CONFIG_INVALID", field="world_uuid")
        try:
            result = await asyncio.wait_for(control.call(request, operation), timeout=10)
            return JSONResponse(result)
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
        return await history_io(control.history,'lookup',world_uuid,request_id)

    @app.get("/api/events")
    async def events(request: HttpRequest, cursor: int = 0):
        cursor = int(request.headers.get("last-event-id", cursor))

        from .event_stream import stream
        return StreamingResponse(stream(registry,request,cursor,control.sessions), media_type="text/event-stream")

    if manager:
        from .instance_api import install
        install(app, manager)
    from .broadcasts import install as broadcasts
    broadcasts(app,control)
    from .monitor_api import install as monitoring
    monitoring(app,registry,manager)
    from importlib.metadata import entry_points
    for extension in entry_points(group='mc.platform.extensions'):
        extension.load()(app,registry,control)
    return app

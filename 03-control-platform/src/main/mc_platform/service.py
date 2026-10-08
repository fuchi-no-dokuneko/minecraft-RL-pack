import asyncio
import os
from pathlib import Path
import grpc
import uvicorn
import yaml
from mcwire.world_pb2_grpc import add_WorldLinkServicer_to_server
from mc_contracts.proxy import launch
from mc_contracts.tls import certificate
from .state import Registry
from .router import Router
from .sessions import Sessions
from .control import Control
from .link import Link
from .api import application
from .instances import InstanceManager
from .expiry import sweep
from .world_history import WorldHistory


async def main():
    app = Path(os.environ["MC_APP"])
    data = app / "data"
    registry = Registry(data / "event-cursor.txt")
    router = Router(registry)
    config=yaml.safe_load((app / "config/config.yaml").read_text())
    history=WorldHistory(data / "operations.sqlite3",config.get("operation_result_retention",256))
    control = Control(registry, router, Sessions(), history)
    expiry = asyncio.create_task(sweep(control))
    manager = InstanceManager(app.parent)
    rpc = grpc.aio.server()
    add_WorldLinkServicer_to_server(Link(registry,control), rpc)
    rpc.add_insecure_port("unix:" + str(data / "grpc.sock"))
    await rpc.start()
    cert, key = certificate(data)
    proxy = launch(app, cert, key)
    server = uvicorn.Server(uvicorn.Config(application(registry, control, manager),
        uds=str(data / "http.sock"), log_level="info"))
    try:
        await server.serve()
    finally:
        expiry.cancel()
        await asyncio.gather(expiry, return_exceptions=True)
        proxy.terminate()
        await asyncio.to_thread(proxy.wait, 5)
        await rpc.stop(2)
        await registry.close()
        await asyncio.to_thread(history.close)


if __name__ == "__main__":
    asyncio.run(main())

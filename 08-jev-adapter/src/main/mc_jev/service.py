import os
from contextlib import asynccontextmanager
from pathlib import Path
import yaml
import uvicorn
from .tools import create


if __name__=='__main__':
    app=Path(os.environ['MC_APP']);data=app/'data';data.mkdir(exist_ok=True)
    config=yaml.safe_load((app/'config/config.yaml').read_text())
    mcp,adapter=create(app,config)
    web=mcp.streamable_http_app()

    @asynccontextmanager
    async def lifespan(server):
        try:
            async with mcp.session_manager.run():yield
        finally:await adapter.close()

    web.router.lifespan_context=lifespan
    uvicorn.run(web,uds=str(data/'jev.sock'),log_level='info')

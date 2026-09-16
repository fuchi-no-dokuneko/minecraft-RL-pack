import os
from pathlib import Path
import uvicorn
from mc_contracts.proxy import launch
from mc_contracts.tls import certificate
from .tools import create

if __name__ == "__main__":
    data = Path(os.environ["MC_APP"]) / "data"
    mcp = create()
    cert, key = certificate(data)
    proxy = launch(data.parent, cert, key, mcp=True)
    try:
        uvicorn.run(mcp.streamable_http_app(), uds=str(data / "mcp.sock"), log_level="info")
    finally:
        proxy.terminate()
        proxy.wait(5)

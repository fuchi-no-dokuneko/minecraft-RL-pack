import json
from contextlib import asynccontextmanager
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mcp_request import request_args


@asynccontextmanager
async def connection():
    factory=lambda **kw:httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:18444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize()
            yield session


async def call(session,name,**args):
    raw=await session.call_tool(name,await request_args(session,name,args))
    assert not raw.isError,raw
    value=json.loads(raw.content[0].text)
    assert value['code']=='OK',value
    return value

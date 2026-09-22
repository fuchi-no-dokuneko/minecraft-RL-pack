import json
from contextlib import asynccontextmanager
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


@asynccontextmanager
async def connected(path):
    def factory(**kw):
        return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444'+path,
                                    httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize()
            yield session


async def call(session,name,args,trace):
    reply=await session.call_tool(name,args)
    trace.append(dict(tool=name,args=args,reply=reply.model_dump(mode='json')))
    assert not reply.isError,reply
    return json.loads(reply.content[0].text),reply.meta

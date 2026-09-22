import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.client import Client
from mc_contracts.game_tags import GameToolType


async def main():
    out={};client=Client()
    try:
        world=next(w for w in client.worlds() if w['connected'] and w['ready']
            and any(a['species'] in ('human_r','witch_r') for a in w['actors']))
        actor=next(a for a in world['actors'] if a['species'] in ('human_r','witch_r'))
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/jev/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();tools=(await session.list_tools()).tools
                assert {t.name for t in tools}=={'jev_observe','jev_decide','jev_step','jev_status'}
                for tool in tools:
                    assert set(tool.inputSchema['properties']['game_type']['enum'])=={v.value for v in GameToolType}
                out['tools']=[t.model_dump(mode='json') for t in tools]
                before=await session.call_tool('jev_status',{});assert not before.isError
                out['api_before']=json.loads(before.content[0].text)
                for format in ('text','json'):
                    reply=await session.call_tool('jev_observe',dict(world_uuid=world['world_uuid'],
                        actor_uuid=actor['actor_uuid'],state_format=format))
                    out[format+'_reply']=reply.model_dump(mode='json')
                    assert not reply.isError and reply.meta['game_type']=='game_state_private',reply
                    result=json.loads(reply.content[0].text);assert result['code']=='OK'
                    assert isinstance(result['state'],str if format=='text' else dict)
                    out[format]=result
                after=await session.call_tool('jev_status',{});out['api_after']=json.loads(after.content[0].text)
                assert out['api_before']==out['api_after']
                out['status']='PASS';print('JEV_MCP_ENDPOINT_TAGS_TEXT_JSON_NO_PROVIDER_CALL_PASS',flush=True)
    except Exception as error:out.update(status='FAIL',error=repr(error));raise
    finally:
        client.close();Path('fan-out/jev-endpoint-result.json').write_text(json.dumps(out,indent=2))


asyncio.run(main())

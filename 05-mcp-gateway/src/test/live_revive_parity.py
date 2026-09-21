import asyncio,json,sys
from pathlib import Path
from types import SimpleNamespace
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.client import Client
sys.path.insert(0,str(Path('03-control-platform/src/test').resolve()))
from revive_parity_case import prepare,summarize,native_template
from handoff_probe import Bridge
from player_tool_probe import PlayerTools

trace=[];out=dict(cases=[])


async def main():
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();b=Bridge(session,trace)
            for blocked in (True,False):
                before=await asyncio.to_thread(prepare,blocked,'mcp-revive-parity-'+str(blocked))
                wid=before['world_uuid'];actor=before['actors'][0]['actor_uuid']
                env=(await b.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-revive-parity')))['env_session_id']
                base=dict(world_uuid=wid,env_session_id=env);lease=None
                try:
                    lease=(await b.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp')))['actor_session_id']
                    context=SimpleNamespace(world=before.copy(),env=env);p=PlayerTools(session,context)
                    p.frame=dict(actor_uuid=actor,actor_session_id=lease)
                    await p.call(native_template()['operation']['args'],tool='actor_cast_potion',ticks=21)
                    client=Client()
                    try:events=client.call(context.world,'GetEvents')['events']
                    finally:client.close()
                    out['cases'].append(dict(summary=summarize(before,context.world,events,blocked),
                        before=before,after=context.world,events=events,tools=p.trace))
                finally:
                    if lease:await b.call('release_actor',dict(base,actor_uuid=actor,actor_session_id=lease))
                    await b.call('release_environment',base)
    out['status']='PASS'

try:asyncio.run(main());print('MCP_REVIVE_BLOCKED_AND_CLEAR_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:out['trace']=trace;Path('fan-out/mcp-revive-parity-result.json').write_text(json.dumps(out,indent=2))

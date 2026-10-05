import asyncio,json
from pathlib import Path
from types import SimpleNamespace
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.heartbeat import Heartbeat
from handoff_probe import Bridge
from player_tool_probe import PlayerTools
from revive_tool_fixture import prepare,verify
from revive_tool_flow import move_and_revive
from mcp_action_trace import verify as action_trace

trace=[];result={}
async def main():
    global result
    before=prepare();ctx=SimpleNamespace(world=dict(before),env='')
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();b=Bridge(session,trace);wid=before['world_uuid']
            ctx.env=(await b.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-four-revive')))['env_session_id']
            base=dict(world_uuid=wid,env_session_id=ctx.env);actor=before['actors'][0]['actor_uuid']
            lease=(await b.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp')))['actor_session_id']
            f=dict(actor_uuid=actor,actor_session_id=lease);beat=Heartbeat(ctx.world,ctx.env,[f])
            p=PlayerTools(session,ctx);p.trace=trace;p.frame=f
            try:
                request_id=await move_and_revive(b,p,ctx,before,base)
                result=dict(status='PASS',world_uuid=wid,episode_id=before['episode_id'],tick=ctx.world['tick'],
                    evidence=verify(ctx.world,before,request_id))
                result['action_events']=action_trace(ctx.world,before,trace,ctx.env)
                print('MCP_MOVE_REVIVE_STEP_FOUR_SPECIES_IDENTITY_RETRY_PASS',flush=True)
            finally:
                result['heartbeat_error']=beat.error;beat.close()
                for op,args in [('release_actor',dict(base,**f)),('release_environment',base)]:
                    try:await b.call(op,args)
                    except AssertionError as error:result.setdefault('cleanup_errors',[]).append(str(error))
                if result.get('status')=='PASS':assert not result.get('cleanup_errors'),result['cleanup_errors']

try:asyncio.run(main())
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/mcp-revive-tool-result.json').write_text(json.dumps(result,indent=2))
    Path('fan-out/mcp-revive-tool-trace.json').write_text(json.dumps(trace,indent=2))

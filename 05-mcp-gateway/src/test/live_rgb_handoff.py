import asyncio,json,subprocess,sys
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from handoff_probe import Bridge

trace=[]
async def main():
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();bridge=Bridge(session,trace,look=dict(yaw=0,pitch=0))
            name=sys.argv[1] if len(sys.argv)>1 else 'b'
            wid=json.loads(Path(f'02-minecraft-runtime/data/{name}/instance.json').read_text())['world_uuid']
            ticket=await bridge.prepare(wid)
            source=Path('fan-out/rgb-handoff-ticket.json');source.write_text(json.dumps(ticket))
            target=Path('fan-out/rgb-handoff-worker.json')
            with Path('fan-out/rgb-handoff-worker.log').open('w') as log:
                await asyncio.to_thread(subprocess.run,['04-rl-toolkit/.local-tool-app/venv/bin/python',
                    '04-rl-toolkit/src/test/rgb_handoff_worker.py',str(source),str(target)],
                    stdout=log,stderr=subprocess.STDOUT,check=True,timeout=120)
            returned=json.loads(target.read_text())['ticket']
            assert returned['episode_id']==ticket['episode_id'] and returned['tick']==20
            env=(await bridge.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-return')))['env_session_id']
            base=dict(world_uuid=wid,env_session_id=env)
            try:
                result=await bridge.step(returned,env,returned['actor_uuid'],returned['actor_session_id'],20)
                assert result['tick_end']==30 and result['observation']['episode_id']==ticket['episode_id']
                assert int(result['event_cursor'])>=int(returned['event_cursor'])
                assert set(map(tuple,returned['visited_cells']))<=set(map(tuple,result['observation']['visited_cells']))
                print('MCP_RGB_GYM_MCP_SAME_EPISODE_PASS',result['tick_end'])
            finally:
                await bridge.call('release_actor',dict(base,actor_uuid=returned['actor_uuid'],actor_session_id=returned['actor_session_id']))
                await bridge.call('release_environment',dict(base,mode='FROZEN'))

try:asyncio.run(main())
finally:Path('fan-out/mcp-rgb-handoff.json').write_text(json.dumps(trace,indent=2))

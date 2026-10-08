"""Only a role's owning MCP transport may keep that lease alive."""
import asyncio,json,sys
from pathlib import Path
from review_mcp_client import connection,call


async def main():
    wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
    result={}
    async with connection() as a:
        env=await call(a,'acquire_environment',world_uuid=wid,job_id='mcp-owner-a')
        base=dict(world_uuid=wid,env_session_id=env['env_session_id'])
        try:
            world=(await call(a,'reset_world',**base))['observation']
            actor=world['actors'][0]['actor_uuid']
            async with connection() as b:
                grant=await call(b,'acquire_actor',**base,actor_uuid=actor,controller_id='mcp-owner-b')
                await asyncio.sleep(7)
                current=(await call(b,'observe_world',world_uuid=wid))['observation']
                assert current['actors'][0]['actor_session_id']==grant['actor_session_id']
            await asyncio.sleep(7)
            current=(await call(a,'observe_world',world_uuid=wid))['observation']
            result.update(tick=current['tick'],actor_session=current['actors'][0]['actor_session_id'])
            assert current['tick']==0
            assert not result['actor_session'],'environment owner renewed disconnected actor owner'
            await call(a,'step_world',**base,incarnation=current['incarnation'],episode_id=current['episode_id'],
                expected_tick=0,n_ticks=1,actions=[],request_id=__import__('uuid').uuid4().hex)
            result['status']='PASS'
        finally:
            await call(a,'release_environment',**base)
            Path('fan-out/mcp-lease-owners-'+sys.argv[1]+'.json').write_text(json.dumps(result,indent=2))
    print('MCP_INDEPENDENT_TRANSPORT_LEASES_PASS')


asyncio.run(main())

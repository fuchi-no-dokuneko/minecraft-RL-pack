"""Losing the environment transport does not revoke another live actor owner."""
import asyncio,json
from pathlib import Path
from uuid import uuid4
from review_mcp_client import connection,call


async def main():
    wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
    async with connection() as b:
        async with connection() as a:
            env=await call(a,'acquire_environment',world_uuid=wid,job_id='disconnect-env-a')
            base=dict(world_uuid=wid,env_session_id=env['env_session_id'])
            world=(await call(a,'reset_world',**base))['observation'];actor=world['actors'][0]['actor_uuid']
            grant=await call(b,'acquire_actor',**base,actor_uuid=actor,controller_id='live-actor-b')
        await asyncio.sleep(7)
        current=(await call(b,'observe_world',world_uuid=wid))['observation']
        assert current['actors'][0]['actor_session_id']==grant['actor_session_id']
        assert current['tick']==0
        env=await call(b,'acquire_environment',world_uuid=wid,job_id='new-env-b')
        base=dict(world_uuid=wid,env_session_id=env['env_session_id'])
        await call(b,'step_world',**base,incarnation=current['incarnation'],episode_id=current['episode_id'],
            expected_tick=0,n_ticks=1,actions=[dict(actor_uuid=actor,actor_session_id=grant['actor_session_id'])],request_id=str(uuid4()))
        await call(b,'release_environment',**base)
        # The same transport now owns only its actor; renewal remains live.
        await asyncio.sleep(7)
        current=(await call(b,'observe_world',world_uuid=wid))['observation']
        assert current['actors'][0]['actor_session_id']==grant['actor_session_id']
        await call(b,'release_actor',world_uuid=wid,env_session_id='',actor_uuid=actor,actor_session_id=grant['actor_session_id'])
    print('MCP_ENV_DISCONNECT_ACTOR_ONLY_RELEASE_PASS')


asyncio.run(main())

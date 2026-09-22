import asyncio


def register(mcp, client):
    @mcp.tool()
    async def observe_actor(world_uuid: str, actor_uuid: str) -> dict:
        """Read one actor's completed state. The private tag is advisory."""
        worlds = await asyncio.to_thread(client.worlds)
        world = next(w for w in worlds if w['world_uuid'] == world_uuid)
        result = await asyncio.to_thread(client.call, world, 'Observe')
        if result['code'] != 'OK':
            return result
        state = result['observation']
        actor = next((a for a in state['actors'] if a['actor_uuid'] == actor_uuid), None)
        identity = {key: state[key] for key in ('world_uuid', 'incarnation', 'episode_id', 'tick', 'snapshot_id')}
        return dict(identity, code='OK' if actor else 'ACTOR_UNKNOWN', actor=actor,
                    request_id=result['request_id'])

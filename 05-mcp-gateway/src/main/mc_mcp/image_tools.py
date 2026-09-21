import asyncio
from .image_content import content


def register(mcp,client):
    @mcp.tool(structured_output=False)
    async def observe_image(world_uuid:str,incarnation:int,episode_id:str,
                            request_id:str,camera_id:str='uat'):
        """Return a native 256x256 PNG and matching world/episode/tick metadata.

        Uses the shared FrameFence and never advances simulation. Configure the
        camera through camera_configure first. Unavailable/stale frames return
        a structured error without an image; no cached screenshot is substituted.
        """
        world=dict(world_uuid=world_uuid,incarnation=incarnation,episode_id=episode_id)
        result=await asyncio.to_thread(client.call,world,'Observe',
            dict(observation=dict(rgb=True,camera_id=camera_id)),'',request_id)
        return content(result)

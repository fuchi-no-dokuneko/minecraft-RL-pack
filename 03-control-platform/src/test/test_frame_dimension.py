import asyncio,base64
from mc_platform.frames import Frames
from test_frames import fixture


def test_old_world_pixels_discard_completed_transition():
    async def run():
        frames=Frames();fence=dict(fixture(),dimension_id='minecraft:the_nether')
        image=dict(fence,rgb=base64.b64encode(bytes(196608)).decode(),dtype='uint8',
            shape=[256,256,3],interpolation=0,resource_ready_ns=1,captured_ns=2,
            rendered_dimension='minecraft:overworld')
        await frames.receive(image)
        result=await frames.attach(dict(code='OK',actual_ticks=10,tick_end=100,frame_fence=fence))
        assert result['code']=='OBSERVATION_UNAVAILABLE' and result['sampling']=='discard'
        assert result['reason']=='wrong rendered dimension'
        assert result['actual_ticks']==10 and result['tick_end']==100
    asyncio.run(run())

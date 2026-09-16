import asyncio
import base64
from uuid import uuid4
from mc_platform.frames import Frames


def fixture():
    return dict(world_uuid="w",incarnation=1,episode_id="e",tick=10,snapshot_id="s",frame_id=str(uuid4()),camera_id="train",resource_pack_id="vanilla")


def test_frame_identity_and_rgb_size():
    async def run():
        frames=Frames()
        fence=fixture()
        image=dict(fence,rgb=base64.b64encode(bytes(196608)).decode(),dtype="uint8",shape=[256,256,3],interpolation=0)
        await frames.receive(image)
        result=await frames.attach(dict(code="OK",actual_ticks=10,frame_fence=fence))
        assert result["sampling"]=="accept"
        assert result["frame"]["tick"]==10
    asyncio.run(run())


def test_wrong_tick_discards_without_rewriting_world_ticks():
    async def run():
        frames=Frames()
        fence=fixture()
        image=dict(fence,tick=9,rgb=base64.b64encode(bytes(196608)).decode(),dtype="uint8",shape=[256,256,3],interpolation=0)
        await frames.receive(image)
        result=await frames.attach(dict(code="OK",actual_ticks=10,tick_end=10,frame_fence=fence))
        assert result["code"]=="OBSERVATION_UNAVAILABLE"
        assert result["sampling"]=="discard"
        assert result["actual_ticks"]==result["tick_end"]==10
    asyncio.run(run())

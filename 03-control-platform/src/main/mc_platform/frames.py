import asyncio
import base64
import time
from collections import OrderedDict
from uuid import UUID
from mc_contracts.errors import DomainError

KEYS=("world_uuid","incarnation","episode_id","tick","snapshot_id","frame_id","camera_id","resource_pack_id","dimension_id")


class Frames:
    def __init__(self):
        self.ready=OrderedDict()
        self.changed=asyncio.Condition()

    async def receive(self, frame):
        try:
            UUID(frame["frame_id"])
            for key in KEYS:
                frame[key]
            if frame.get('code')=='OBSERVATION_UNAVAILABLE':
                if not isinstance(frame.get('reason'),str) or not frame['reason']:raise ValueError('missing failure reason')
            else:
                pixels=base64.b64decode(frame["rgb"],validate=True)
                if len(pixels)!=196608 or frame["shape"]!=[256,256,3] or frame["dtype"]!="uint8" or frame["interpolation"]!=0:
                    raise ValueError("invalid RGB frame")
                if frame['captured_ns']<=frame['resource_ready_ns']:raise ValueError('resources not ready at capture')
        except (KeyError,ValueError,TypeError) as error:
            raise DomainError("CONFIG_INVALID",reason=str(error)) from error
        async with self.changed:
            self.ready[frame["frame_id"]]=(time.monotonic(),frame)
            while len(self.ready)>32:
                self.ready.popitem(last=False)
            self.changed.notify_all()
        return {"code":"OK"}

    async def attach(self, result):
        started=time.monotonic()
        value=await self.wait(result)
        return dict(value,timings=dict(value.get('timings',{}),frame_wait_ms=(time.monotonic()-started)*1000))

    async def wait(self, result):
        fence=result.get("frame_fence")
        if not fence:
            return dict(result,code="OBSERVATION_UNAVAILABLE",sampling="discard",reason="missing FrameFence")
        try:
            async with asyncio.timeout(5):
                async with self.changed:
                    while fence["frame_id"] not in self.ready:
                        await self.changed.wait()
                    created,frame=self.ready.pop(fence["frame_id"])
            if time.monotonic()-created>5 or any(frame[k]!=fence[k] for k in KEYS):
                raise ValueError("stale or mismatched frame")
            if frame.get('code')=='OBSERVATION_UNAVAILABLE':raise ValueError(frame['reason'])
            if frame.get('rendered_dimension')!=fence['dimension_id']:raise ValueError('wrong rendered dimension')
            return dict(result,frame=frame,sampling="accept")
        except (TimeoutError,ValueError) as error:
            return dict(result,code="OBSERVATION_UNAVAILABLE",sampling="discard",reason=str(error) or "render timeout")

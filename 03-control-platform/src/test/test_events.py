import asyncio
import json
from types import SimpleNamespace
from mc_platform.state import Registry
from mc_platform.event_stream import stream


def test_expired_cursor_receives_current_snapshot():
    r=Registry()
    w=SimpleNamespace(world_uuid="w",incarnation=1,info={"episode_id":"e","tick":0})
    for i in range(10010):
        r.event(w,"DAMAGE",{"tick":i})
    assert len(r.events)==10000
    assert r.events[0]["event_id"]=="11"
    assert r.events[-1]["tick"]==10009

    class Request:
        async def is_disconnected(self):return False

    async def check():
        generator=stream(r,Request(),0)
        value=await anext(generator)
        data=json.loads(value.split("data: ",1)[1])
        assert data["event_type"]=="SNAPSHOT_REQUIRED"
        assert data["event_cursor"]=="10010"
        await generator.aclose()
    asyncio.run(check())

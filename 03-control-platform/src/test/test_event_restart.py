import json
from types import SimpleNamespace
import asyncio
from mc_platform.state import Registry
from mc_platform.event_stream import stream


class ConnectedRequest:
    async def is_disconnected(self):
        return False


def register(registry):
    return registry.register(SimpleNamespace(world_uuid='world',incarnation=1),dict(episode_id='episode',tick=0))


def test_reconnect_after_platform_restart_with_new_events(tmp_path):
    path=tmp_path/'cursor.txt'
    old=Registry(path);world=register(old)
    for tick in range(5):
        old.event(world,'CONFIG_APPLIED',dict(tick=tick))
    saved=old.event_counter
    restarted=Registry(path);world=register(restarted)
    for tick in range(8):
        restarted.event(world,'CONFIG_APPLIED',dict(tick=tick+5))
    async def check():
        source=stream(restarted,ConnectedRequest(),saved)
        frame=await anext(source);await source.aclose()
        data=json.loads(frame.split('data: ',1)[1])
        assert data['event_type']=='SNAPSHOT_REQUIRED'
        assert int(data['event_cursor'])>saved
        assert data['worlds'][0]['world_uuid']=='world'
    asyncio.run(check())


def test_long_event_stream_remains_monotonic_after_restart(tmp_path):
    path=tmp_path/'cursor.txt'
    registry=Registry(path);world=register(registry)
    for tick in range(10001):
        registry.event(world,'CONFIG_APPLIED',dict(tick=tick))
    saved=registry.event_counter
    registry=Registry(path);register(registry)
    assert registry.event_counter>saved

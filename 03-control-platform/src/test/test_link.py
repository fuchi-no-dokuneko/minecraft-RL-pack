import asyncio
import pytest
from mc_contracts.models import Request
from mc_contracts.wire import packet
from mc_platform.state import Registry
from mc_platform.router import Router


def test_two_worlds_route_separately_and_retry_submits_once():
    async def scenario():
        registry = Registry()
        worlds = [registry.register(packet("", world_uuid=name, incarnation=1).identity,
                    {"episode_id": "episode"}) for name in ["a", "b"]]
        router = Router(registry)
        calls = []
        for w in worlds:
            request = Request(request_id="same-id", world_uuid=w.world_uuid,
                              incarnation=1, episode_id="episode")
            calls.extend([asyncio.create_task(router.invoke(request, "Observe")) for _ in range(3)])
        await asyncio.sleep(.01)
        for w in worlds:
            assert w.queue.qsize() == 1
            command = await w.queue.get()
            assert command.identity.world_uuid == w.world_uuid
            w.pending["same-id"].set_result({"code": "OK", "source": w.world_uuid})
        results = await asyncio.gather(*calls)
        assert [r["source"] for r in results] == ["a"]*3 + ["b"]*3
    asyncio.run(scenario())

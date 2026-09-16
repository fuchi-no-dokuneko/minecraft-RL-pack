import httpx
from mc_contracts.client import Client


def test_wait_for_platform_and_requested_incarnation(monkeypatch):
    client=Client()
    responses=iter([httpx.ConnectError("platform starting"),
        [dict(world_uuid="world",incarnation=1,connected=True,ready=True)],
        [dict(world_uuid="world",incarnation=2,connected=True,ready=True)]])
    def worlds():
        value=next(responses)
        if isinstance(value,Exception):raise value
        return value
    monkeypatch.setattr(client,"worlds",worlds)
    monkeypatch.setattr("mc_contracts.client.time.sleep",lambda _:None)
    try:
        assert client.wait_world("world",2)["incarnation"]==2
    finally:client.close()

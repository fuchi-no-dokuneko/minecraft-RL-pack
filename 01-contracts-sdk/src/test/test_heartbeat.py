from types import SimpleNamespace as NS
import httpx
from mc_contracts import heartbeat


def run(monkeypatch,replies,clock=None):
    seen=[];closed=[]
    def call(*args):
        value=replies.pop(0);seen.append(value)
        if isinstance(value,Exception):raise value
        return value
    client=NS(call=call,close=lambda:closed.append(True))
    monkeypatch.setattr(heartbeat,'Client',lambda _:client)
    if clock:monkeypatch.setattr(heartbeat.time,'monotonic',lambda:next(clock))
    worker=object.__new__(heartbeat.Heartbeat)
    worker.world,worker.env,worker.actors,worker.url={},'lease',[],'local'
    worker.error=None;worker.stop_event=NS(wait=lambda _:not replies)
    worker.run();assert closed==[True]
    return worker,seen


def test_transient_link_and_busy_recover_without_dropping_heartbeat(monkeypatch):
    worker,seen=run(monkeypatch,[httpx.ConnectError('link restart'),dict(code='BUSY'),dict(code='OK')])
    assert len(seen)==3 and worker.error is None


def test_conflict_and_expired_reconnect_stop_refresh(monkeypatch):
    worker,seen=run(monkeypatch,[dict(code='CONTROL_CONFLICT'),dict(code='OK')])
    assert len(seen)==1 and worker.error['code']=='CONTROL_CONFLICT'
    worker,seen=run(monkeypatch,[dict(code='WORLD_UNAVAILABLE'),dict(code='OK')],iter([0,6]))
    assert len(seen)==1 and worker.error['code']=='WORLD_UNAVAILABLE'

"""The running input worker must clear transient errors after discovery recovers."""
import json,threading,time
from types import SimpleNamespace
from mc_camera import native_input


def test_registry_loss_and_recovery(tmp_path,monkeypatch):
    world=dict(world_uuid='world',incarnation=1,episode_id='episode',tick=0,
        mode='FROZEN',actors=[],connected=True)
    (tmp_path/'view.json').write_text(json.dumps(world))
    registry=SimpleNamespace(mode='missing')
    def worlds():
        if registry.mode=='error':raise ConnectionError('test registry offline')
        return [] if registry.mode=='missing' else [world.copy()]
    session=SimpleNamespace(client=SimpleNamespace(worlds=worlds,close=lambda:None),
        world=None,env='',lease=None,actor=None,code='READY',feedback='',receipt={},
        heartbeat=lambda:None,release=lambda:None)
    monkeypatch.setattr(native_input,'NativeSession',lambda url:session)
    stop=threading.Event();thread=threading.Thread(target=native_input.run,
        args=(tmp_path,'unused',stop));thread.start()
    def wait(code):
        deadline=time.monotonic()+4
        while time.monotonic()<deadline:
            try:
                row=json.loads((tmp_path/'input-state.json').read_text())
                if row['code']==code:return row
            except (OSError,ValueError):pass
            time.sleep(.02)
        raise AssertionError((code,session.code))
    try:
        wait('WAITING_FOR_WORLD');registry.mode='ready'
        assert wait('READY')['episode_id']=='episode'
        registry.mode='error';wait('INPUT_UNAVAILABLE')
        registry.mode='ready';row=wait('READY')
        assert row['tick']==0 and row['lease'] is None and row['env_session_id']==''
    finally:stop.set();thread.join(5)
    assert not thread.is_alive()

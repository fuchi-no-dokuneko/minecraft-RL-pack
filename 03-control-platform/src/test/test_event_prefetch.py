import asyncio,threading
import pytest
from mc_platform.event_counter import EventCounter
from mc_platform import event_ranges


def test_slow_real_fsync_does_not_block_loop_or_publish_unreserved_ids(tmp_path,monkeypatch):
    async def run():
        path=tmp_path/'cursor.txt';counter=EventCounter(path);old_limit=counter.limit
        entered,release=threading.Event(),threading.Event();sync=event_ranges.os.fsync
        def slow(fd):
            if threading.current_thread().name.startswith('event-cursor') and not entered.is_set():
                entered.set();assert release.wait(3)
            return sync(fd)
        monkeypatch.setattr(event_ranges.os,'fsync',slow)
        counter.current=old_limit-2500
        first=counter.take()
        try:
            assert await asyncio.to_thread(entered.wait,1)
            ids=[]
            for _ in range(100):
                ids.append(counter.take());await asyncio.sleep(0)
            assert ids==list(range(first+1,first+101)) and max(ids)<=old_limit
            assert not counter.pending.done()
            counter.current=old_limit
            with pytest.raises(OSError,match='EVENT_CURSOR_NOT_READY'):counter.take()
            assert counter.current==old_limit
        finally:release.set()
        await asyncio.wrap_future(counter.pending)
        next_id=counter.take();assert next_id>old_limit
        await counter.close()
        resumed=await asyncio.to_thread(EventCounter,path)
        assert resumed.take()>next_id
        await resumed.close()
    asyncio.run(run())

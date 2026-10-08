import asyncio,threading
import pytest
from mc_platform.event_counter import EventCounter
from mc_platform import event_ranges


def test_failed_reservation_recovers_without_restarting_or_reusing_ids(tmp_path,monkeypatch):
    async def run():
        path=tmp_path/'cursor.txt';counter=EventCounter(path)
        sync=event_ranges.os.fsync;failed=threading.Event()
        def once(fd):
            if threading.current_thread().name.startswith('event-cursor') and not failed.is_set():
                failed.set();raise OSError('one transient disk failure')
            return sync(fd)
        monkeypatch.setattr(event_ranges.os,'fsync',once)
        counter.current=counter.limit-2500;counter.take()
        with pytest.raises(OSError):await asyncio.wrap_future(counter.pending)
        counter.current=counter.limit;previous=counter.current;value=None
        try:
            for _ in range(100):
                try:value=counter.take();break
                except OSError:await asyncio.sleep(.01)
            assert value is not None,'recovered disk still uses poisoned prefetch'
            assert value>previous and value<=int(path.read_text())
            ids=[counter.take() for _ in range(20)]
            assert ids==list(range(value+1,value+21))
        finally:await counter.close()
        resumed=await asyncio.to_thread(EventCounter,path)
        try:assert resumed.take()>ids[-1]
        finally:await resumed.close()
    asyncio.run(run())

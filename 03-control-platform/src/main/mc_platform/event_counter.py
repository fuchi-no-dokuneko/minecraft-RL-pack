"""Publish only reserved IDs; prefetch durable ranges off the running loop."""
import asyncio,time,logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from .event_ranges import reserve


class EventCounter:
    def __init__(self,path=None):
        self.path=Path(path) if path is not None else None
        self.current=self.limit=0;self.pending=None;self.pool=None;self.retry_after=0
        if self.path:self.current,self.limit=reserve(self.path)

    def take(self):
        if self.path:
            try:asyncio.get_running_loop();running=True
            except RuntimeError:running=False
            if self.pending is not None and self.pending.done() and self.pending.exception() is not None:
                logging.getLogger(__name__).warning('Event range reservation failed; retrying: %s',self.pending.exception())
                self.pending=None;self.retry_after=time.monotonic()+.1
            if running and self.limit-self.current<=2500 and self.pending is None and time.monotonic()>=self.retry_after:
                if self.pool is None:self.pool=ThreadPoolExecutor(max_workers=1,thread_name_prefix='event-cursor')
                self.pending=self.pool.submit(reserve,self.path)
            if self.current>=self.limit:
                if self.pending is not None and self.pending.done():
                    self.current,self.limit=self.pending.result();self.pending=None
                elif running:raise OSError('EVENT_CURSOR_NOT_READY')
                else:self.current,self.limit=reserve(self.path)
        self.current+=1;return self.current

    async def close(self):
        if self.pending is not None:
            await asyncio.gather(asyncio.wrap_future(self.pending),return_exceptions=True)
        if self.pool:await asyncio.to_thread(self.pool.shutdown,wait=True)

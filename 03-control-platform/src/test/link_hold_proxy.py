"""Pause relay delivery without dropping or altering encrypted bytes."""
import asyncio


class HoldProxy:
    def __init__(self):
        self.gate=asyncio.Event();self.gate.set()
        self.blocked=asyncio.Event();self.tasks=set()

    async def start(self):
        self.server=await asyncio.start_server(self.accept,'127.0.0.1',18445)

    async def accept(self,reader,writer):
        task=asyncio.current_task();self.tasks.add(task);remote=None;workers=[]
        try:
            other,remote=await asyncio.open_connection('127.0.0.1',18443)
            async def forward(source,target):
                while data:=await source.read(65536):
                    if not self.gate.is_set():self.blocked.set()
                    await self.gate.wait();target.write(data);await target.drain()
            workers=[asyncio.create_task(forward(reader,remote)),asyncio.create_task(forward(other,writer))]
            await asyncio.wait(workers,return_when=asyncio.FIRST_COMPLETED)
        except (OSError,ConnectionError):pass
        finally:
            for worker in workers:worker.cancel()
            await asyncio.gather(*workers,return_exceptions=True)
            writer.close()
            if remote:remote.close()
            self.tasks.discard(task)

    async def close(self):
        self.gate.set();self.server.close();await self.server.wait_closed()
        tasks=list(self.tasks)
        for task in tasks:task.cancel()
        await asyncio.gather(*tasks,return_exceptions=True)

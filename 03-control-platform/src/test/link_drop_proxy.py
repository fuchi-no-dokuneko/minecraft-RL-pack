"""Project-owned TCP relay: discard traffic while keeping sockets open."""
import asyncio


class DropProxy:
    def __init__(self):self.paused=False;self.tasks=set();self.dropped=0

    async def start(self):
        self.server=await asyncio.start_server(self.accept,'127.0.0.1',18445)

    async def accept(self,reader,writer):
        task=asyncio.current_task();self.tasks.add(task);remote=None;workers=[]
        try:
            other,remote=await asyncio.open_connection('127.0.0.1',18443)
            async def forward(source,target):
                while data:=await source.read(65536):
                    if self.paused:self.dropped+=len(data)
                    else:target.write(data);await target.drain()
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
        self.server.close();await self.server.wait_closed()
        tasks=list(self.tasks)
        for task in tasks:task.cancel()
        await asyncio.gather(*tasks,return_exceptions=True)

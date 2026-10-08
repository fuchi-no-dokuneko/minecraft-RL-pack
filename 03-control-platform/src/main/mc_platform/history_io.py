"""Keep history encoding, SQLite waits and disk commits off the I/O loop."""
import asyncio


async def history_io(history,method,*args):
    return await asyncio.to_thread(getattr(history,method),*args)

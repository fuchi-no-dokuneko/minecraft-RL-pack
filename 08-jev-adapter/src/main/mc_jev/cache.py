import asyncio
from collections import OrderedDict
from .models import AdapterError


class Calls:
    def __init__(self):self.entries=OrderedDict()

    async def run(self, request, execute, operation):
        key=(request.world_uuid,request.incarnation,request.request_id,execute)
        value=request.model_dump(mode='json')
        if key in self.entries:
            previous,task=self.entries[key]
            if previous!=value:raise AdapterError('REQUEST_CONFLICT')
            return await asyncio.shield(task)
        if len(self.entries)>=256:
            oldest=next(iter(self.entries))
            if not self.entries[oldest][1].done():raise AdapterError('BUSY')
            self.entries.pop(oldest)
        task=asyncio.create_task(operation(request,execute))
        self.entries[key]=(value,task)
        return await asyncio.shield(task)

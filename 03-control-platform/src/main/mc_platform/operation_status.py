from .history_io import history_io


async def lookup(control,world_uuid,request_id):
    tasks=[task for (world,_,key),task in control.requests.items()
           if world==world_uuid and key==request_id]
    if not tasks:return await history_io(control.history,'lookup',world_uuid,request_id)
    task=tasks[-1]
    if not task.done():return dict(status='RUNNING')
    if task.cancelled() or task.exception():return dict(status='OUTCOME_UNKNOWN')
    value=task.result()
    return dict(status='OUTCOME_UNKNOWN' if value.get('code')=='OUTCOME_UNKNOWN' else 'COMPLETED',result=value)

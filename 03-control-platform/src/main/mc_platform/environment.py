from mc_contracts.errors import DomainError
from mc_contracts.models import Step, Act
from .tasks import TaskEvaluator
from .task_reset import prepare
from .observation_coverage import enforce


async def environment(service, request, operation, world):
    wid=world.world_uuid
    read=operation in {"Observe","GetEvents","GetDamageLedger","GetOccupancy","DistanceBetween","NearestSpeciesToPoint","GetStorage","GetRegionSnapshot","GetSpawnConfig","GetAdvancements","GetCapabilities","GetCameras","SetCamera"}
    rgb=request.args.get("observation",{}).get("rgb")
    if read and not rgb:
        return enforce(await service.router.invoke(request,operation),request.args)
    if not read:
        service.sessions.environment(wid,request.env_session_id)
    if wid in service.busy:
        raise DomainError("BUSY",actual_ticks=0)
    if operation=="Reset":request.args=prepare(world,request.args)
    if operation=="Step":
        step=Step.model_validate(request.args)
        for actor in step.actions:
            service.sessions.actor(wid,actor.actor_uuid,actor.actor_session_id)
        request.args=step.model_dump(exclude_none=True)
    if operation=="Act":
        act=Act.model_validate(request.args)
        actor=act.frame
        service.sessions.actor(wid,actor.actor_uuid,actor.actor_session_id)
        request.args=act.model_dump(exclude_none=True)
    service.busy.add(wid)
    try:
        task=service.evaluators.setdefault(wid,TaskEvaluator())
        if operation=="Step":task.synchronize(world.info)
        result=enforce(await service.router.invoke(request,operation),request.args)
        if result["code"]=="OK":
            if operation=="Reset":
                task.reset(result["observation"])
                from .lease_recovery import retain
                retain(service.sessions,world,expiry=False)
            elif operation=="Step":
                result=task.evaluate(result)
            if rgb:
                result=await service.frames.attach(result)
        return result
    finally:
        service.busy.discard(wid)

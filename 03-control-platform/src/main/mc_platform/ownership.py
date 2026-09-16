from mc_contracts.errors import DomainError


async def ownership(service, request, operation):
    w = service.registry.get(request.world_uuid)
    s, args = service.sessions, request.args
    if operation != "AcquireEnvironment" and w.world_uuid in s.environments:
        s.environment(w.world_uuid, request.env_session_id)
    if operation == "AcquireEnvironment":
        lease = s.acquire(s.environments, w.world_uuid, args["job_id"])
        try:
            result = await service.router.invoke(request, operation)
            if result["code"] != "OK":
                raise DomainError(result["code"])
        except Exception:
            s.environments.pop(w.world_uuid, None)
            raise
        return dict(result, env_session_id=lease["session_id"])
    if operation == "AcquireActor":
        if w.world_uuid in s.environments:
            s.environment(w.world_uuid, request.env_session_id)
        actor = next((a for a in w.info.get("actors", [])
                      if a["actor_uuid"] == args["actor_uuid"]), None)
        if not actor:
            raise DomainError("ACTOR_UNKNOWN")
        if actor["species"] not in {"witch_r", "human_r"}:
            raise DomainError("ACTOR_KIND_UNSUPPORTED")
        key = w.world_uuid, args["actor_uuid"]
        lease = s.acquire(s.actors, key, args["controller_id"])
        args["actor_session_id"] = lease["session_id"]
        try:
            result = await service.router.invoke(request, operation)
            if result["code"] != "OK":
                raise DomainError(result["code"])
        except Exception:
            s.actors.pop(key, None)
            raise
        return dict(result, actor_session_id=lease["session_id"])
    if operation in {"ReleaseActor", "TransferActor"}:
        key = w.world_uuid, args["actor_uuid"]
        s.actor(*key, args["actor_session_id"])
        lease = dict(s.actors[key])
        if operation == "TransferActor":
            from uuid import uuid4
            lease.update(session_id=str(uuid4()), controller_id=args["next_controller_id"])
            args["next_session_id"] = lease["session_id"]
        result = await service.router.invoke(request, operation)
        if result["code"] == "OK":
            s.actors.pop(key)
            if operation == "TransferActor":
                s.actors[key] = lease
        return dict(result, actor_session_id=lease["session_id"])
    s.environment(w.world_uuid, request.env_session_id)
    result = await service.router.invoke(request, operation)
    if result["code"] == "OK":
        s.environments.pop(w.world_uuid, None)
    return result

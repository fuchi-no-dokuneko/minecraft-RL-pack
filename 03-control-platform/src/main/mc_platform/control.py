import asyncio
from mc_contracts.errors import DomainError
from mc_contracts.models import Step
from .ownership import ownership
from .tasks import TaskEvaluator
from pydantic import ValidationError


class Control:
    def __init__(self, registry, router, sessions):
        self.registry, self.router, self.sessions = registry, router, sessions
        self.requests, self.evaluators = {}, {}

    async def call(self, request, operation):
        key = request.world_uuid, request.incarnation, request.request_id
        if key not in self.requests:
            self.requests[key] = asyncio.create_task(self.execute(request, operation))
        return await asyncio.shield(self.requests[key])

    async def execute(self, request, operation):
        try:
            w = self.registry.get(request.world_uuid)
            if request.incarnation != w.incarnation:
                raise DomainError("WORLD_UNAVAILABLE")
            if request.episode_id != w.info.get("episode_id"):
                raise DomainError("STALE_EPISODE")
            if operation.startswith(("Acquire", "Release", "Transfer")):
                result = await ownership(self, request, operation)
            elif operation == "Heartbeat":
                self.sessions.environment(w.world_uuid, request.env_session_id)
                for a in request.args.get("actors", []):
                    self.sessions.actor(w.world_uuid, a["actor_uuid"], a["actor_session_id"])
                result = {"code": "OK"}
            else:
                if operation != "Observe":
                    self.sessions.environment(w.world_uuid, request.env_session_id)
                if operation == "Step":
                    step = Step.model_validate(request.args)
                    for a in step.actions:
                        self.sessions.actor(w.world_uuid, a.actor_uuid, a.actor_session_id)
                    request.args = step.model_dump(exclude_none=True)
                    if w.world_uuid not in self.evaluators:
                        task = TaskEvaluator()
                        task.reset(w.info)
                        self.evaluators[w.world_uuid] = task
                result = await self.router.invoke(request, operation)
                if result["code"] == "OK" and operation in {"Step", "Reset"}:
                    evaluator = self.evaluators.setdefault(w.world_uuid, TaskEvaluator())
                    if operation == "Reset":
                        evaluator.reset(result["observation"])
                    else:
                        result = evaluator.evaluate(result)
            return dict(result, request_id=request.request_id, world_uuid=w.world_uuid)
        except DomainError as error:
            return dict(error.result(), request_id=request.request_id)
        except ValidationError as error:
            return dict(code="CONFIG_INVALID", actual_ticks=0, reason=str(error))

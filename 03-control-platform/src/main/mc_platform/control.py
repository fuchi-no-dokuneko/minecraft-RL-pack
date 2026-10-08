import asyncio
from mc_contracts.errors import DomainError
from mc_contracts.models import Step
from .ownership import ownership
from .tasks import TaskEvaluator
from pydantic import ValidationError
from .history import History
from .request_log import recorded
from .environment import environment
from .frames import Frames


class Control:
    def __init__(self, registry, router, sessions, history=None):
        self.registry, self.router, self.sessions = registry, router, sessions
        self.requests, self.evaluators = {}, {}
        self.history = history or History()
        self.busy,self.frames=set(),Frames()

    async def call(self, request, operation):
        return await recorded(self, request, operation)

    async def execute(self, request, operation):
        try:
            w = self.registry.get(request.world_uuid)
            if not w.reconciled:raise DomainError('BUSY',actual_ticks=0,reason='World ownership reconciliation')
            if request.incarnation != w.incarnation:
                raise DomainError("WORLD_UNAVAILABLE")
            if request.episode_id != w.info.get("episode_id"):
                raise DomainError("STALE_EPISODE")
            if operation.startswith(("Acquire", "Release", "Transfer")):
                if w.world_uuid in self.busy:
                    raise DomainError("BUSY",actual_ticks=0)
                self.busy.add(w.world_uuid)
                try:result = await ownership(self, request, operation)
                finally:self.busy.discard(w.world_uuid)
            elif operation == "Heartbeat":
                actors=request.args.get("actors", [])
                if not request.env_session_id and not actors:raise DomainError('CONTROL_CONFLICT')
                if request.env_session_id:self.sessions.environment(w.world_uuid, request.env_session_id)
                for a in actors:
                    self.sessions.actor(w.world_uuid, a["actor_uuid"], a["actor_session_id"])
                result = {"code": "OK"}
            else:
                result = await environment(self,request,operation,w)
            return dict(result, request_id=request.request_id, world_uuid=w.world_uuid)
        except DomainError as error:
            return dict(error.result(), request_id=request.request_id)
        except ValidationError as error:
            return dict(code="CONFIG_INVALID", actual_ticks=0, reason=str(error))

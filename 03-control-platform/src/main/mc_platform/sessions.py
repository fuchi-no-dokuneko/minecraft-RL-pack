import time
from uuid import uuid4
from mc_contracts.errors import DomainError


class Sessions:
    def __init__(self, timeout=5):
        self.actors, self.environments = {}, {}
        self.timeout = timeout

    def acquire(self, store, key, controller_id):
        old = store.get(key)
        if old:
            raise DomainError("CONTROL_CONFLICT", controller_id=old["controller_id"])
        lease = dict(session_id=str(uuid4()), controller_id=controller_id,
                     deadline=time.monotonic() + self.timeout)
        store[key] = lease
        return lease

    def check(self, store, key, session_id):
        lease = store.get(key)
        if not lease or lease["session_id"] != session_id:
            raise DomainError("CONTROL_CONFLICT")
        if lease["deadline"] <= time.monotonic():
            raise DomainError("CONTROL_CONFLICT", reason="lease expired")
        lease["deadline"] = time.monotonic() + self.timeout
        return lease

    def actor(self, world, actor, session):
        return self.check(self.actors, (world, actor), session)

    def environment(self, world, session):
        return self.check(self.environments, world, session)

    def expired(self):
        now = time.monotonic()
        for label, store in [("actor", self.actors), ("environment", self.environments)]:
            for key, lease in list(store.items()):
                if lease["deadline"] <= now:
                    del store[key]
                    yield label, key, lease

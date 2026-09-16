import asyncio
from dataclasses import dataclass, field
from mc_contracts.errors import DomainError
from collections import deque


@dataclass
class World:
    world_uuid: str
    incarnation: int
    info: dict
    queue: asyncio.Queue = field(default_factory=asyncio.Queue)
    pending: dict = field(default_factory=dict)
    operations: dict = field(default_factory=dict)
    sequence: int = 0
    connected: bool = True


class Registry:
    def __init__(self):
        self.worlds = {}
        self.events = deque(maxlen=10000)
        self.event_counter = 0

    def register(self, identity, info):
        old = self.worlds.get(identity.world_uuid)
        if old and old.incarnation >= identity.incarnation and old.connected:
            raise DomainError("CONTROL_CONFLICT", reason="incarnation already linked")
        w = World(identity.world_uuid, identity.incarnation, info)
        w.sequence = info.get("command_seq", 0)
        self.worlds[w.world_uuid] = w
        self.event(w, "WORLD_REGISTERED", info)
        return w

    def get(self, key):
        w = self.worlds.get(key)
        if not w or not w.connected:
            raise DomainError("WORLD_UNAVAILABLE")
        return w

    def event(self, w, kind, payload):
        self.event_counter += 1
        event = dict(event_id=str(self.event_counter), world_uuid=w.world_uuid,
                     incarnation=w.incarnation, episode_id=payload.get("episode_id",w.info.get("episode_id")),
                     tick=payload.get("tick",w.info.get("tick",0)), event_type=kind, payload=payload)
        self.events.append(event)
        return event

    def listing(self):
        return [dict(w.info, world_uuid=w.world_uuid, incarnation=w.incarnation,
                     connected=w.connected) for w in self.worlds.values()]

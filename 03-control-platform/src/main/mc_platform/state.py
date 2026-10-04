import asyncio
from copy import deepcopy
from dataclasses import dataclass, field
from mc_contracts.errors import DomainError
from collections import deque
from .event_counter import EventCounter
from .episodes import Episodes


@dataclass
class World:
    world_uuid: str
    incarnation: int
    info: dict
    queue: asyncio.Queue = field(default_factory=asyncio.Queue)
    pending: dict = field(default_factory=dict)
    dispatched: dict = field(default_factory=dict)
    operations: dict = field(default_factory=dict)
    sequence: int = 0
    connected: bool = True
    reconciled: bool = True


class Registry:
    def __init__(self, cursor_path=None):
        self.worlds = {}
        self.events = deque(maxlen=10000)
        self.counter=EventCounter(cursor_path)
        self.event_counter = self.counter.current
        self.episodes=Episodes(cursor_path.with_name('episodes.json') if cursor_path else None)

    def register(self, identity, info):
        old = self.worlds.get(identity.world_uuid)
        if old and (old.incarnation>identity.incarnation or old.incarnation==identity.incarnation and old.connected):
            raise DomainError("CONTROL_CONFLICT", reason="incarnation already linked")
        if old:
            if old.incarnation!=identity.incarnation:
                self.episodes.abort(self,old,'INCARNATION_REPLACED')
            old.connected=False
            for future in old.pending.values():
                if not future.done():future.set_exception(DomainError('OUTCOME_UNKNOWN'))
            while not old.queue.empty():old.queue.get_nowait()
            old.queue.put_nowait(None)
        w = World(identity.world_uuid, identity.incarnation, info)
        w.sequence = info.get("command_seq", 0)
        self.worlds[w.world_uuid] = w
        self.episodes.set(w)
        self.event(w, "WORLD_REGISTERED", info)
        return w

    def get(self, key):
        w = self.worlds.get(key)
        if not w or not w.connected:
            raise DomainError("WORLD_UNAVAILABLE")
        return w

    def event(self, w, kind, payload):
        self.event_counter = self.counter.take()
        event = dict(event_id=str(self.event_counter), world_uuid=w.world_uuid,
                     incarnation=w.incarnation, episode_id=payload.get("episode_id",w.info.get("episode_id")),
                     tick=payload.get("tick",w.info.get("tick",0)), event_type=kind, payload=deepcopy(payload))
        self.events.append(event)
        return event

    def listing(self):
        return [dict(w.info, world_uuid=w.world_uuid, incarnation=w.incarnation,
                     connected=w.connected,ready=bool(w.info.get('ready')) and w.reconciled)
                for w in self.worlds.values()]

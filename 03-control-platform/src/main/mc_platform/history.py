import json
import zlib
from .history_retention import retain
from .history_indexes import ensure
from .history_connections import Connections


class History(Connections):
    """Persist request outcomes so evicting memory cannot repeat a mutation."""
    def __init__(self, path=":memory:", result_limit=256):
        if type(result_limit) is not int or result_limit < 1:
            raise ValueError("operation_result_retention must be a positive integer")
        self.result_limit, self.counts = result_limit, {}
        self.connections(path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS operations (world TEXT, incarnation INTEGER, request TEXT, result BLOB, PRIMARY KEY(world, incarnation, request))")
        self.db.execute("CREATE INDEX IF NOT EXISTS operations_world_order ON operations(world)")
        ensure(self.db)

    def get(self, key):
        row = self.db.execute("SELECT result FROM operations WHERE world=? AND incarnation=? AND request=?", key).fetchone()
        if row is None:
            return None
        if row[0] == b"":
            return dict(code="STALE_REQUEST", request_id=key[2], reason="RESULT_EXPIRED")
        return dict(code="OUTCOME_UNKNOWN", request_id=key[2]) if row[0] is None else json.loads(zlib.decompress(row[0]))

    def begin(self, key):
        with self._writes:
            self.db.execute("INSERT INTO operations VALUES (?,?,?,NULL)", key)
            self.db.commit()

    def maintain(self, world):
        with self._writes:
            wid=world.world_uuid
            self.counts[wid]=self.counts.get(wid,0)+1
            if self.counts[wid]%64==0:
                retain(self.db,wid,world.incarnation,self.result_limit)

    def finish(self, key, value):
        raw = json.dumps(value).encode()
        # Large RGB replies favor latency; zlib's stored blocks keep old readers.
        data = zlib.compress(raw, level=0 if len(raw)>=65536 else 1)
        with self._writes:
            self.db.execute("UPDATE operations SET result=? WHERE world=? AND incarnation=? AND request=?", (data, *key))
            self.db.commit()

    def lookup(self, world, request):
        row = self.db.execute("SELECT incarnation FROM operations WHERE world=? AND request=? ORDER BY incarnation DESC LIMIT 1", (world, request)).fetchone()
        if row is None:
            return dict(status="OUTCOME_UNKNOWN")
        value = self.get((world,row[0],request))
        if value.get("reason") == "RESULT_EXPIRED":
            return dict(status="OUTCOME_UNKNOWN", reason="RESULT_EXPIRED")
        return dict(status="OUTCOME_UNKNOWN") if value["code"] == "OUTCOME_UNKNOWN" else dict(status="COMPLETED",result=value)


def prune(tasks, limit=256):
    for key, task in list(tasks.items()):
        if len(tasks) <= limit:
            break
        if task.done():
            del tasks[key]

import json
import sqlite3
import zlib


class History:
    """Persist request outcomes so evicting memory cannot repeat a mutation."""
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS operations (world TEXT, incarnation INTEGER, request TEXT, result BLOB, PRIMARY KEY(world, incarnation, request))")

    def get(self, key):
        row = self.db.execute("SELECT result FROM operations WHERE world=? AND incarnation=? AND request=?", key).fetchone()
        if row is None:
            return None
        return dict(code="OUTCOME_UNKNOWN", request_id=key[2]) if row[0] is None else json.loads(zlib.decompress(row[0]))

    def begin(self, key):
        self.db.execute("INSERT INTO operations VALUES (?,?,?,NULL)", key)
        self.db.commit()

    def finish(self, key, value):
        data = zlib.compress(json.dumps(value).encode())
        self.db.execute("UPDATE operations SET result=? WHERE world=? AND incarnation=? AND request=?", (data, *key))
        self.db.commit()

    def lookup(self, world, request):
        row = self.db.execute("SELECT incarnation FROM operations WHERE world=? AND request=? ORDER BY incarnation DESC LIMIT 1", (world, request)).fetchone()
        if row is None:
            return dict(status="OUTCOME_UNKNOWN")
        value = self.get((world,row[0],request))
        return dict(status="OUTCOME_UNKNOWN") if value["code"] == "OUTCOME_UNKNOWN" else dict(status="COMPLETED",result=value)


def prune(tasks, limit=256):
    for key, task in list(tasks.items()):
        if len(tasks) <= limit:
            break
        if task.done():
            del tasks[key]

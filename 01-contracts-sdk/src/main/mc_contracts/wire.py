import json
from mcwire.world_pb2 import Identity, WorldPacket


def packet(kind, operation="", body=None, **identity):
    return WorldPacket(identity=Identity(**identity), kind=kind,
                       operation=operation,
                       body_json=json.dumps(body or {}, allow_nan=False))


def body(message):
    return json.loads(message.body_json or "{}")

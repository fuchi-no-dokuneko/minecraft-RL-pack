import json
import uuid
import grpc
import world_pb2 as pb
import world_pb2_grpc as service
from .paths import TLS, PORTS, CONFIG

class Client:
    def __init__(self, instance='a'):
        self.timeout=CONFIG['rpc_timeout_seconds']
        credentials = grpc.ssl_channel_credentials((TLS/'server.pem').read_bytes())
        self.channel = grpc.secure_channel(
            f"127.0.0.1:{PORTS['rpc_'+instance]['port']}", credentials)
        self.stub = service.WorldStub(self.channel)

    def call(self, method, *, expected_tick=-1, data=None, action=None, **kw):
        if method=='InitScenario':
            from .scene_assets import load
            data=load(overrides=data)
        req = pb.Request(request_id=kw.pop('request_id', str(uuid.uuid4())),
                         expected_tick=expected_tick, **kw)
        if data is not None:
            req.data_json = json.dumps(data)
        if action is not None:
            req.action.CopyFrom(pb.ActorAction(**action))
        reply = getattr(self.stub, method)(req, timeout=self.timeout)
        return dict(ok=reply.ok, code=reply.code, tick=reply.tick,
                    request_id=reply.request_id,
                    data=json.loads(reply.data_json or '{}'))

    def close(self):
        self.channel.close()

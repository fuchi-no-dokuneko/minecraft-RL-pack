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
            import yaml
            from .paths import ROOT
            defaults=yaml.safe_load((ROOT/'server/config/content-config/scenario.yaml').read_text())
            data={**defaults,**(data or {})}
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

import json
import sys
import time
import grpc
from lab.rpc import Client
from lab.process_state import status

name=sys.argv[1] if len(sys.argv)>1 else 'a'
deadline=time.monotonic()+180
while time.monotonic()<deadline:
    if not status(name)['running']:
        raise SystemExit('SERVER_EXITED')
    c=Client(name)
    try:
        r=c.call('Observe')
        print(json.dumps(r));break
    except grpc.RpcError:
        time.sleep(1)
    finally:c.close()
else:raise SystemExit('RPC_READINESS_TIMEOUT')

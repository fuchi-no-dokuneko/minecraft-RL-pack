import json,sys
import grpc
from lab.manager import stop,start
from lab.rpc import Client

name=sys.argv[1]
print(json.dumps(stop(name)),flush=True)
print(json.dumps(start(name)),flush=True)
c=Client(name);grpc.channel_ready_future(c.channel).result(timeout=120)
r=c.call('Observe');assert r['ok'],r
print(json.dumps({'ready':True,'tick':r['tick'],'actors':len(r['data']['actors'])}))
c.close()

"""Keep session evidence when a training attempt cannot finish."""
import json,sys,time


def record(env,directory):
    value=dict(status='ABORTED',observed_unix=time.time(),error=repr(sys.exc_info()[1]),
        heartbeat_error=env.heartbeat.error,world=env.world,leases=env.leases,
        last_transition=getattr(env,'last_transition',None))
    (directory/'failure.json').write_text(json.dumps(value,indent=2,default=str))

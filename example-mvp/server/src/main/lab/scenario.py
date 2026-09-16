import json,time
from pathlib import Path
from .scene_assets import load
from .rpc import Client
from .reset import reset

def build(instance='a',path=None):
    data=load(path);start=time.perf_counter()
    reset(instance,data['world_copy']);copied=time.perf_counter()
    c=Client(instance)
    try:
        result=c.call('InitScenario',data=data);assert result['ok'],result
        from .paths import RUNTIME
        return {'result':result,'world_restore_and_start_seconds':copied-start,
          'scenario_seconds':time.perf_counter()-copied,
          'disk_bytes':sum(p.stat().st_size for p in (RUNTIME/instance/'world').rglob('*') if p.is_file())}
    finally:c.close()

if __name__=='__main__':
    import sys
    print(json.dumps(build(sys.argv[1] if len(sys.argv)>1 else 'a')))

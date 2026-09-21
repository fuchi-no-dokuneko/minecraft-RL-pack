import json
import subprocess
import time
from pathlib import Path
import psutil
from mc_contracts.client import Client


def proxy_drop():
    state=json.loads(Path('03-control-platform/data/process.json').read_text())
    parent=psutil.Process(state['pid']);assert parent.create_time()==state['created']
    workers=[p for p in parent.children(recursive=True) if p.cmdline()[0]=='nginx: worker process']
    assert len(workers)==1
    workers[0].terminate();return workers[0].pid


def restart_platform():
    results=[]
    for args in (['03-control-platform/start.sh','--stop'],['03-control-platform/start.sh']):
        p=subprocess.run(args,capture_output=True,text=True,timeout=30)
        results.append(dict(args=args,code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        assert p.returncode==0,results
    return results


def wait_reconciled(client,before,timeout=15):
    # Observe consumes a fresh command sequence after the link registration.
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            world=client.wait_world(before['world_uuid'],before['incarnation'],timeout=2)
            result=client.call(world,'Observe')
            if result['code']=='OK' and result['observation']['command_seq']>before['command_seq']:
                return result['observation']
        except Exception:pass
        time.sleep(.1)
    raise TimeoutError('World link reconciliation')


def reconcile_event(client,wid,cursor):
    deadline=time.monotonic()+10
    with client.http.stream('GET','/api/events',params=dict(cursor=cursor)) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            assert time.monotonic()<deadline,'Missing WORLD_RECONCILED'
            if line.startswith('data: '):
                event=json.loads(line[6:])
                if event.get('world_uuid')==wid and event['event_type']=='WORLD_RECONCILED':return event
    raise AssertionError('Event stream ended')

import json,sys,time
from pathlib import Path
from isolation_fixture import crash
from live_session import LiveWorld


out=Path(sys.argv[1]);events=[];t=None;last=-1
def elapsed():
    if (out/'result.json').exists():return 2100
    p=out/'resources.jsonl'
    if not p.exists() or not p.stat().st_size:return -1
    with p.open('rb') as f:
        f.seek(max(0,p.stat().st_size-65536));lines=f.read().splitlines()
    for line in reversed(lines):
        try:return json.loads(line)['at']
        except (ValueError,KeyError):pass
    return -1


def event(kind,**fields):
    events.append(dict(phase=kind,at=elapsed(),**fields))
    (out/'fault-events.json').write_text(json.dumps(events,indent=2))
    print(kind,events[-1]['at'],flush=True)


try:
    t=LiveWorld('a','capacity-fault-world-a');t.call('Reset',dict(scene='castle_smoke',seed=11))
    instance=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())
    event('A_READY',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
    deadline=time.monotonic()+2400;next_reset=0
    while True:
        assert time.monotonic()<deadline,'CAPACITY_DEADLINE'
        at=elapsed()
        if at>=2100:break
        phase=0 if at<300 else 1 if at<600 else 2 if at<900 else 3 if at<1200 else 4 if at<1500 else 5
        if phase!=last:
            event(('WARMUP','A_PAUSED','A_RESET','A_CRASHED','A_RESTARTING','A_ACTIVE')[phase]);last=phase
            if phase==3:t.close();t=None;crash(instance)
            if phase==4:
                from mc_contracts.client import Client
                client=Client()
                try:
                    r=client.http.post('/api/instances',json=dict(name='a',port=25565,composition='full'));r.raise_for_status()
                finally:client.close()
                t=LiveWorld('a','capacity-fault-world-a-restarted')
                t.call('Reset',dict(scene='castle_smoke',seed=11));t.call('SetConfig',dict(mode='SPRINT'))
                event('A_READY_AGAIN',incarnation=t.world['incarnation'])
        if phase==2 and at>=next_reset:
            t.call('Reset');next_reset=at+5
        if phase==5:
            if t.world['tick']>=1900:t.call('Reset')
            t.step(100)
        time.sleep(.25)
    event('DONE')
except BaseException as error:event('FAILED',error=repr(error));raise
finally:
    if t:t.close()

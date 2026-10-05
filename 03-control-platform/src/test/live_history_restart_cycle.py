"""Verify expired-request protection across an actual control-platform restart."""
import json,subprocess,sys
from pathlib import Path
from mc_contracts.client import Client

out={};client=Client()
try:before={w['world_uuid']:w for w in client.worlds() if w['connected']}
finally:client.close()
assert len(before)==2,before
try:
    for args in [['--stop'],[]]:
        run=subprocess.run(['03-control-platform/start.sh',*args],capture_output=True,text=True,timeout=30)
        out['stop' if args else 'start']=dict(exit_code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        assert run.returncode==0,out
    client=Client()
    try:
        out['worlds']=[client.wait_world(wid,w['incarnation'],timeout=60) for wid,w in before.items()]
    finally:client.close()
    for w in out['worlds']:
        assert w['episode_id']==before[w['world_uuid']]['episode_id']
        assert w['tick']==before[w['world_uuid']]['tick']
    subprocess.run([sys.executable,Path(__file__).with_name('live_history_restart.py')],check=True)
    out['status']='PASS'
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/history-restart-cycle.json').write_text(json.dumps(out,indent=2))

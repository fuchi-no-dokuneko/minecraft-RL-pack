"""Exercise browser control of an advanced monster in the already rebuilt checkout."""
import hashlib,json,subprocess,sys,time,urllib.request,ssl
from pathlib import Path
import grpc
from lab.paths import ROOT
from lab.manager import start
from lab.rpc import Client

harness=Path(__file__).resolve().parents[1];records=[]
for name in ['a','api']:records.append(start(name))
c=Client();grpc.channel_ready_future(c.channel).result(timeout=120)
assert c.call('InitScenario',data={'seed':712367})['ok']
assert c.call('Fixture',data={'op':'actor','actor_id':'advanced','x':0,'z':4})['ok']
assert c.call('Step',expected_tick=c.call('Observe')['tick'],ticks=3)['ok'];c.close()
deadline=time.monotonic()+15
while True:
    try:
        urllib.request.urlopen('https://127.0.0.1:18443/',context=ssl._create_unverified_context(),timeout=1).close();break
    except Exception:
        assert time.monotonic()<deadline;time.sleep(.2)
commands=[['node',str(harness/'client-browser/uat-monster.mjs')],
 [sys.executable,str(harness/'tools/test-control-cycle.py')]]
for command in commands:
    r=subprocess.run(command,cwd=ROOT);records.append({'command':command,'exit_code':r.returncode});assert r.returncode==0
inputs={str(p.relative_to(harness)):hashlib.sha256(p.read_bytes()).hexdigest()
 for p in [harness/'client-browser/uat-monster.mjs',harness/'tools/test-control-cycle.py']}
result={'pass':True,'application_source_commit':'ada913f93898c962940723d5442207bb33ac3cdd',
 'evaluation_script_sha256':inputs,'records':records}
(ROOT/'evidence/closure/monster-controls.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))

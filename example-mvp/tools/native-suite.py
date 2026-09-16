"""Run real desktop observation and input experiments sequentially."""
import json,subprocess,time
from pathlib import Path

records=[]
client=subprocess.Popen(['./run-python','tools/record.py','fresh-native-process','./client-observer/launch.sh'])
def run(label,args):
    p=subprocess.run(['./run-python','tools/record.py','fresh-native-'+label,'./run-python',*args])
    records.append({'label':label,'command':args,'exit_code':p.returncode})
    assert p.returncode==0,(label,p.returncode)
try:
    run('ready',['tools/wait-observer.py'])
    run('keys',['client-observer/test-native-input.py'])
    run('probe',['client-observer/test-moving-probe.py'])
    run('cameras',['client-observer/test-cameras.py'])
    run('videos',['client-observer/test-videos.py'])
    run('barriers',['client-observer/test-frame-errors.py'])
    run('image-policy',['-m','lab.image_training','evidence/training/images-fresh'])
    run('natural-sources',['client-observer/test-natural-spawns.py'])
    run('natural-weights',['client-observer/test-natural-weights.py'])
    run('appearance-on',['client-observer/test-appearance-traces.py','observer-on'])
    run('disconnect',['client-observer/test-native-disconnect.py'])
    run('appearance-off',['client-observer/test-appearance-traces.py','observer-off'])
finally:
    subprocess.run(['./run-python','tools/stop-observer.py'],check=True)
    client.wait(timeout=30)
    out=Path('evidence/closure');out.mkdir(exist_ok=True)
    result={'pass':len(records)==12 and all(r['exit_code']==0 for r in records),
      'commands':records,'native_launcher_exit_code':client.returncode,
      'launcher_stop':'intentional SIGTERM after disconnect test'}
    (out/'native-suite.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))

"""Export the project's own building geometry once as the immutable scene template."""
import gzip,hashlib,json,time
from pathlib import Path
import yaml
from lab.rpc import Client

c=Client('b');scene=c.call('InitScenario');assert scene['ok'],scene
export=c.call('Fixture',data={'op':'schematic_export'});assert export['ok'],export
p=Path(export['data']['file']);sha=hashlib.sha256(p.read_bytes()).hexdigest()
target=Path('assets/templates/house.schem')
if p.resolve()!=target.resolve():target.write_bytes(p.read_bytes())
snapshot=c.call('GetRegionSnapshot',data={'min':[-5,-60,-5],'max':[0,-56,0],'page_size':512})
assert snapshot['ok'],snapshot
root=Path('evidence/schematic');root.mkdir(exist_ok=True)
with gzip.open(root/f'baseline-{time.time_ns()}.json.gz','wt') as f:
    json.dump({'export':export,'snapshot':snapshot,'sha256':sha,'source':'Project-authored Scene.house geometry'},f)
config=Path('server/config/content-config/scenario.yaml')
data=yaml.safe_load(config.read_text());data['templates']={'house':{'file':'assets/templates/house.schem','sha256':sha}}
config.write_text(yaml.safe_dump(data,sort_keys=False))
print(json.dumps({'file':str(p),'sha256':sha,'bytes':p.stat().st_size}));c.close()

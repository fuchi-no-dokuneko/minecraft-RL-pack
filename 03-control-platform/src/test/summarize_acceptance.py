import argparse,json
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('directory');a=p.parse_args();root=Path(a.directory)
(root/'index.json').unlink(missing_ok=True)
cases=[]
for number in range(1,21):
    key=f'G{number:02}';runs=sorted(root.glob(key+'-*/result.json'))
    assert runs,('MISSING_CASE',key)
    value=json.loads(runs[-1].read_text());assert value['status'] in {'PASS','FAIL'},value
    assert value['commands'] and value['artifacts'],('MISSING_EVIDENCE',key)
    for artifact in value['artifacts']:
        path=runs[-1].parent/artifact['copy'];assert path.is_file() and path.stat().st_size==artifact['bytes'],path
    cases.append(dict(id=key,status=value['status'],result=str(runs[-1]),scope=value['scope'],
        commands=len(value['commands']),seconds=value['seconds'],
        previous_runs=[dict(result=str(r),status=json.loads(r.read_text())['status']) for r in runs[:-1]]))
result=dict(generated_at=datetime.now(timezone.utc).isoformat(),cases=cases,
    counts=dict(Counter(c['status'] for c in cases)),
    meaning='Execution results for declared fixtures; complete requirement qualification is in the separate 141-criterion review.')
(root/'index.json').write_text(json.dumps(result,indent=2));print(json.dumps(result['counts']))

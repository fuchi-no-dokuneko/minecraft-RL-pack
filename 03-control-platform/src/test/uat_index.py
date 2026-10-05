"""Index executed assertions and retries without inferring acceptance coverage."""
import argparse,json
from collections import Counter
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('directory');args=p.parse_args()
root=Path(args.directory);groups={}
for path in sorted((root/'suites').glob('*/*/*/result.json')):
    value=json.loads(path.read_text())
    key=(path.parts[-4],*value['argv'][1:])
    groups.setdefault(key,[]).append(dict(path=str(path),status=value['status'],
        uat=value['uat'],seconds=value['seconds'],argv=value['argv'],
        source_commit=value.get('versions',{}).get('commit')))
rows=[]
for (suite,*command),attempts in groups.items():
    latest=attempts[-1]
    rows.append(dict(suite=suite,command=command,uat=latest['uat'],
        status=latest['status'],attempts=attempts,
        had_failure=any(r['status']=='FAIL' for r in attempts)))
result=dict(scope='Executed script assertions only; 141 acceptance criteria require separate evidence review.',
    commands=len(rows),counts=dict(Counter(r['status'] for r in rows)),results=rows)
(root/'executed-index.json').write_text(json.dumps(result,indent=2))
print(json.dumps(dict(commands=result['commands'],counts=result['counts'])))

"""Recover completed self-checking cases after the parent evidence runner died."""
import json,sys
from pathlib import Path
from acceptance_artifacts import collect
from redstone_compare import compare
from uat_versions import versions

root=Path.cwd();kind=sys.argv[1]
if kind=='reset':
    suite='reset';index=0;script='live_c4_reset.py';uat='U26';options=['--cycles','100','--rebuilds','100','--label','uat20261006-c4']
    d=json.loads(Path('fan-out/uat20261006-c4-result.json').read_text())
    assert d['status']=='PASS' and len(d['cycles'])==200
    for mode in ('runtime','rebuild'):
        rows=[r for r in d['cycles'] if r['mode']==mode]
        assert [r['index'] for r in rows]==list(range(100))
        assert len({r['episode_id'] for r in rows})==100
    marker='rebuild 100 PASS';patterns=['uat20261006-c4*.json','uat20261006-c4*.jsonl']
elif kind=='redstone':
    suite='references';index=6;script='live_redstone_reference.py';uat='U04';options=[]
    marker='NATIVE_REFERENCE_PLAY_SPRINT_REDSTONE_3_REPLAYS_PASS'
    patterns=['redstone-result.json','redstone-*/*.json*','redstone-*/*.log']
    compare(root)
else:raise ValueError(kind)
base=Path('fan-out/uat20261006-run/suites')/suite
folders=sorted(base.glob(f'*/{index:03d}-{Path(script).stem}'))
folder=next(p for p in reversed(folders) if not (p/'result.json').exists())
log=(folder/'console.log').read_text();assert marker in log and 'Traceback' not in log
cmd=[str(root/'03-control-platform/.local-tool-app/venv/bin/python'),str(root/'03-control-platform/src/test'/script),*options]
result=dict(status='PASS',argv=cmd,uat=uat,exit_code=None,seconds=None,
    scope='Completed native assertions recovered; parent exit code unavailable',
    recovery=dict(command=sys.argv,assertion_marker=marker,verified_now_versions=versions()),
    artifacts=collect(patterns,folder,0))
(folder/'result.json').write_text(json.dumps(result,indent=2))
p=folder.parent/'summary.json';rows=json.loads(p.read_text()) if p.exists() else []
assert all(r['index']!=index for r in rows)
rows.append(dict(index=index,uat=uat,script=script,status='PASS',result=str(folder/'result.json')))
p.write_text(json.dumps(rows,indent=2));print('RECOVERED_NATIVE_ASSERTIONS',kind,flush=True)

import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from gameplay_probe import GameplayProbe
from castle_geometry import capture,foundation,template

manager=InstanceManager(Path.cwd());prior=manager.status('a');out={};t=None
baseline={}
for line in Path('fan-out/castle-a-baseline-pages.jsonl').read_text().splitlines():
    for row in json.loads(line)['result']['records']:baseline[tuple(row['position'])]=row['state']
earlier=json.loads(Path('fan-out/castle-geometry-result.json').read_text())
assert earlier['status']=='PASS' and len(earlier['worlds'])==2
try:
    manager.stop('a');out['start']=manager.start('uat-c',25565,'control')
    t=GameplayProbe('uat-c','castle-third-trace')
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    rows,meta=capture(t,'c-baseline');assert rows==baseline
    assert t.world['world_uuid'] not in {w['world_uuid'] for w in earlier['worlds']}
    structure={p for p,s in rows.items() if s['block_id']=='minecraft:stone_bricks'}
    assert 1900<=len(structure)<=2100
    out.update(status='PASS',third=meta,foundation=foundation(rows),
        template=template(rows,structure,t.world['castle_template']),earlier=earlier['worlds'],
        simultaneous_world_limit=2,source_evidence='castle-geometry-result.json')
    print('NATIVE_THREE_LOGICAL_CASTLES_TWO_SIMULTANEOUS_WORLDS_PASS',flush=True)
finally:
    if t:t.close()
    manager.stop('uat-c')
    out['restored_a']=manager.start('a',prior['port'],prior['composition'],settings=prior.get('settings'))
    Path('fan-out/castle-third-result.json').write_text(json.dumps(out,indent=2))

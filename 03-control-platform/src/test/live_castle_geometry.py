import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from castle_geometry import capture,foundation,template

out={};baseline=None;worlds=[];variants=[]
try:
    for name in ('a','b'):
        t=GameplayProbe(name,'castle-geometry-'+name+'-trace')
        try:
            t.call('Reset',dict(scene='castle_smoke',seed=11))
            rows,meta=capture(t,name+'-baseline');meta['foundation']=foundation(rows)
            structure={p for p,s in rows.items() if s['block_id']=='minecraft:stone_bricks'}
            assert 1900<=len(structure)<=2100 and len(structure)==t.world['castle_blocks']
            meta['template']=template(rows,structure,t.world['castle_template'])
            meta['structure_count']=len(structure);worlds.append(meta)
            if baseline is None:baseline=rows;out['structure_positions']=sorted(structure)
            else:assert rows==baseline
            if name=='b':
                source='minecraft:stone_bricks'
                for target in ('minecraft:oak_planks','minecraft:deepslate_tiles'):
                    changed=t.call('ReplaceMaterials',dict(mapping={source:target}))
                    assert changed['replaced']=={source:len(structure)} and changed['structure_total']==len(structure)
                    current,meta=capture(t,'b-'+target.split(':')[1])
                    assert {p for p,s in current.items() if s['block_id']==target}==structure
                    assert {p:s for p,s in current.items() if p not in structure}=={p:s for p,s in baseline.items() if p not in structure}
                    assert all(current[p]['properties']==baseline[p]['properties'] for p in structure)
                    meta.update(replacement=changed,foundation=foundation(current));variants.append(meta);source=target
                t.call('Reset');current,meta=capture(t,'b-restored');assert current==baseline
                out['reset']=meta
        finally:t.close()
    out.update(status='PASS',worlds=worlds,variants=variants,max_worlds=2,
        scope='Two worlds per user hardware amendment; full region equality, no sampled-only geometry claim')
    print('CASTLE_TWO_WORLDS_1985_BLOCKS_SIX_LAYERS_MATERIALS_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),worlds=worlds,variants=variants);raise
finally:Path('fan-out/castle-geometry-result.json').write_text(json.dumps(out,indent=2))

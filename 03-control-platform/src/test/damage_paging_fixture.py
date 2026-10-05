"""Leave a native ledger with enough events for MCP and GUI pagination."""
import json
from pathlib import Path
from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','damage-paging-fixture')
try:
    blocks=cell(-4,-13)+cell(4,-13)
    blocks += [dict(x=x,y=64,z=-13,block='minecraft:lava') for x in (-4,4)]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='left',species='zombie_r',x=-3.5,z=-12.5),
        dict(key='right',species='zombie_r',x=4.5,z=-12.5)],
        config=dict(scene_blocks=blocks,pickup_species=[],
                    species_attributes=dict(zombie_r=dict(max_health=200)))))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(120)
    ledger=t.call('GetDamageLedger',dict(page_size=16))
    assert ledger['event_count']>16 and ledger['total_damage']>0
    Path('fan-out/damage-paging-fixture-result.json').write_text(json.dumps(ledger,indent=2))
    print('NATIVE_DAMAGE_PAGING_FIXTURE_READY',ledger['event_count'],flush=True)
finally:t.close()

"""Replay baseline fluid evolution across coordinates and partial chunks."""
import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('a','review-fluid');results=[]
try:
    for x,y in [(0,64),(64,64),(-65,80),(3,96)]:
        r=dict(dimension_id='minecraft:overworld',xmin=x-16,xmax=x+16,
               ymin=y,ymax=y+32,zmin=-16,zmax=16)
        config=dict(world_region=r,score_region=r,
            target_region=dict(r,xmin=x,xmax=x+1,ymax=y+2,zmin=0,zmax=1),
            foundation=dict(top_y=y-1,layers=['minecraft:bedrock']+['minecraft:stone']*5),
            castle_template=dict(template_id='castle_smoke',placement_origin=[x,y,0],material='minecraft:stone_bricks'),
            scene_blocks=[dict(x=x,y=y,z=-12,block='minecraft:water')],initial_potions=0)
        t.call('Reset',dict(scene='gameplay',config=config,
            actors=[dict(key='w',species='witch_r',x=x+8.5,z=-14.5)]))
        t.call('SetConfig',dict(mode='SPRINT'));traces=[]
        for attempt in range(3):
            if attempt:t.call('Reset')
            box=dict(r,xmin=x-3,xmax=x+4,ymax=y+1,zmin=-15,zmax=-8)
            before=t.call('GetRegionSnapshot',dict(region=box,fields=['scheduled_updates']))
            t.step(30)
            after=t.call('GetRegionSnapshot',dict(region=box,fields=['blocks']))
            water=[v['position'] for v in after['records'] if v['state']['block_id']=='minecraft:water']
            traces.append(dict(schedules=len(before['records']),water=water))
        results.append(dict(origin=[x,y],traces=traces))
        assert traces[0]==traces[1]==traces[2],results[-1]
        assert traces[0]['schedules']==1 and len(traces[0]['water'])>1,results[-1]
        # Raised foundations have a drop at the region edge, changing flow shape.
        if y==64:assert len(traces[0]['water'])==49,results[-1]
    print('REVIEW_FLUID_TRANSLATED_ELEVATED_REPLAY_PASS')
finally:
    Path('fan-out/review-fluid-result.json').write_text(json.dumps(results,indent=2));t.close()

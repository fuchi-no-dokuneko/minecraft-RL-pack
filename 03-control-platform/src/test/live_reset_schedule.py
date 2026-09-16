import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','reset-schedule')
region=dict(dimension_id='minecraft:overworld',xmin=-16,ymin=64,zmin=-16,xmax=16,ymax=96,zmax=16)
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-14)],
        config=dict(scene_blocks=[dict(x=4,y=64,z=-10,block='minecraft:water')])))
    def scheduled():
        result=t.call('GetRegionSnapshot',dict(region=region,fields=['scheduled_updates'],page_size=200))
        rows=result['records']
        assert result['next_cursor'] is None
        return [{k:v for k,v in r.items() if k not in {'native_trigger_tick','sub_tick_order'}} for r in rows]
    baseline=scheduled()
    assert baseline
    t.step(2)
    t.call('Reset')
    repeated=scheduled()
    result=dict(baseline=baseline,repeated=repeated,equal=baseline==repeated)
    Path('fan-out/reset-schedule-comparison.json').write_text(json.dumps(result,indent=2))
    assert baseline==repeated,result
    print('NATIVE_RESET_SCHEDULE_PASS',len(baseline))
finally:t.close()

import json
import time
from pathlib import Path
from reset_probe import ResetProbe

Path('fan-out/reset-cycles.jsonl').write_text('')
t=ResetProbe('b','reset-cycles')
apple=dict(item_id='minecraft:apple',count=3)
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5,souls=5),
        dict(key='w',species='witch_r',x=-4,z=-12.5)],config=dict(initial_stock=[apple],pickup_species=[],scene_blocks=[
            dict(x=0,y=64,z=-10,block='minecraft:chest'),dict(x=4,y=64,z=-10,block='minecraft:water')])))
    h=t.acquire('human_r');w=t.acquire('witch_r');t.call('SetConfig',dict(mode='SPRINT'))
    baseline=t.facts();region=t.region();durations=[]
    def interact(name,**args):
        return t.step(1,[dict(h,operation=dict(action_type='player_interact',args=dict(operation_id=name,**args)))])
    for i in range(100):
        t.step(1,[dict(h,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=h['actor_uuid'],item=apple)))])
        interact('interact_block',x=0,y=64,z=-10,face='NORTH')
        interact('slot_click',slot=54,button=0,slot_action='QUICK_MOVE')
        interact('close_container')
        t.step(10,[dict(h,operation=dict(action_type='drop_souls',args=dict(amount=2))),
            dict(w,operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=-1,z=0))))])
        assert len(t.world['actors'])>2 and t.world['ground_souls']==2
        region_id=t.world['spawn']['regions'][0]['region_id']
        t.call('AddSpawnEffect',dict(region_id=region_id,multiplier=2,duration_ticks=100))
        started=time.perf_counter();t.call('Reset');durations.append(time.perf_counter()-started)
        state=t.facts();current=t.region()
        if state!=baseline or current!=region:
            Path('fan-out/reset-cycle-difference.json').write_text(json.dumps(dict(index=i,baseline=baseline,current=state,baseline_region=region,current_region=current),indent=2))
            raise AssertionError(f'Reset {i} differs')
    Path('fan-out/reset-cycles-result.json').write_text(json.dumps(dict(count=100,baseline=baseline,region=region,reset_seconds=durations),indent=2))
    print('NATIVE_DIRTY_RESET_SELECTED_STATE_100_PASS',sum(durations),max(durations))
finally:t.close()

import copy,json
from pathlib import Path
from live_session import LiveWorld
from reset_baseline_case import setup,capture,BLOCKS,SWORD

t=LiveWorld('b','scene-containers-trace');result={};path=Path('fan-out/scene-containers-result.json')
try:
    setup(t);baseline=capture(t);episode=t.world['episode_id']
    cases=[]
    def block(**changes):return dict(copy.deepcopy(BLOCKS[0]),**changes)
    cases.append(('not_container',[block(block='minecraft:stone')]))
    cases.append(('slot_range',[block(items=[dict(slot=27,stack=SWORD)])]))
    cases.append(('duplicate_slot',[block(items=[dict(slot=0,stack=SWORD)]*2)]))
    cases.append(('stack_limit',[block(items=[dict(slot=0,stack=dict(item_id='minecraft:apple',count=65))])]))
    cases.append(('duplicate_position',[block(),block()]))
    result['rejections']=[]
    for name,blocks in cases:
        reply=t.call('Reset',dict(config=dict(scene_blocks=blocks)),code='CONFIG_INVALID')
        assert reply['actual_ticks']==0 and capture(t)==baseline and t.world['episode_id']==episode
        result['rejections'].append(dict(case=name,result=reply))
    result.update(status='PASS',world_uuid=t.world['world_uuid'],episode_id=episode,baseline=baseline)
    print('NATIVE_SCENE_CONTAINER_VALIDATION_ATOMIC_REJECTION_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()

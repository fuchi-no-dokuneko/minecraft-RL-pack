import json
from pathlib import Path
from live_session import LiveWorld
from recipe_fixture import action

t=LiveWorld('a','block-outline-trace');out={'cases':[]};path=Path('fan-out/block-outline-result.json')
try:
    for kind in ('brewing_stand','furnace','enchanting_table','chest'):
        for blocked,far in ((False,False),(True,False),(False,True)):
            t.release_actors()
            blocks=[dict(block='minecraft:'+kind,x=0,y=64,z=-10)]
            if blocked:blocks.extend(dict(block='minecraft:stone',x=x,y=y,z=-11)
                for x in range(-1,2) for y in range(64,67))
            t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-15.5 if far else -12.5)],
                config=dict(scene_blocks=blocks)))
            f=t.acquire('human_r');before=t.actor('human_r');tick=t.world['tick']
            result=t.step(1,[action(t,f,'interact_block',x=0,y=64,z=-10,face='NORTH')],
                code='OUT_OF_RANGE' if blocked or far else 'OK')
            if blocked or far:
                assert result['actual_ticks']==0;t.call('Observe')
                assert t.world['tick']==tick and t.actor('human_r')==before
            else:assert t.actor('human_r')['player_screen']['type']!='player'
            out['cases'].append(dict(block=kind,occluded=blocked,far=far,result=result['code'],tick=t.world['tick']))
    out['status']='PASS';print('NATIVE_BLOCK_OUTLINE_VISIBLE_OCCLUDED_RANGE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()

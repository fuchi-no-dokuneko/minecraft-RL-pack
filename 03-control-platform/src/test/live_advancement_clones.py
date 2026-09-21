import json
from pathlib import Path
from advancement_fixture import AdvancementWorld
from birth_template_case import progress,TABLE

t=AdvancementWorld('b','advancement-clones-trace');result={}
path=Path('fan-out/advancement-clones-result.json')
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='a',species='human_r',x=-10.5,z=-14.5,souls=5),
        dict(key='b',species='human_r',x=10.5,z=-14.5)],config=dict(initial_stock=[TABLE],day_minutes=600)))
    actor=t.world['actors'][0]['actor_uuid'];target=t.world['actors'][1]['actor_uuid']
    frame=t.control(actor);t.item(frame,TABLE)
    t.step(1,[dict(frame,operation=dict(action_type='trade_souls',args=dict(recipient_actor_uuid=target,amount=1)))])
    assert t.query(actor,'minecraft:story/root')['done'] and t.query(actor,'mc:soul_trade')['done']
    clone=t.call('CloneHuman',dict(source_actor_uuid=actor,position=dict(x=.5,y=64,z=-14.5)))['actor']
    assert clone['actor_uuid']!=actor and clone['inventory']==[]
    rows=progress(t,clone['actor_uuid'])
    assert not any(r['done'] or any(c['obtained'] for c in r['criteria']) for r in rows)
    assert t.query(actor,'minecraft:story/root')['done'] and t.query(actor,'mc:soul_trade')['done']
    result.update(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
        source_actor_uuid=actor,clone=clone,progress=rows,events=t.call('GetEvents'))
    print('NATIVE_CLONE_TEMPLATE_INDEPENDENT_FULL_ADVANCEMENT_PROGRESS_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()

import json
from pathlib import Path
from damage_probe import DamageProbe

t=DamageProbe('a','damage-absorption-trace');out={}
try:
    apple=dict(item_id='minecraft:golden_apple',count=1)
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='attacker',species='human_r',x=.5,z=-14.5),
        dict(key='victim',species='human_r',x=.5,z=-12.5)],config=dict(initial_stock=[apple])))
    frames=[]
    for actor in t.world['actors']:
        lease=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='absorption'))
        frame=dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease['actor_session_id'])
        frames.append(frame);t.leases.append(frame)
    attacker,victim=frames;t.call('SetConfig',dict(mode='SPRINT'))
    t.withdraw(victim,apple);t.interact(victim,'use_item',ticks=35);t.step(65)
    before=t.world.copy()
    t.step(1,[dict(attacker,operation=dict(action_type='attack',args=dict(target_actor_uuid=victim['actor_uuid'])))])
    result,events=t.ledger();assert len(events)==1,events
    hit=events[0]['payload']
    assert hit['source_actor_uuid']==attacker['actor_uuid'] and hit['actor_uuid']==victim['actor_uuid']
    assert hit['damage']==0 and hit['absorption_delta']==1 and not hit['instant_death'],hit
    assert hit['health_before']==hit['health_after']==20 and result['total_damage']==0
    out.update(status='PASS',before=before,after=t.world,ledger=result,events=events)
    print('NATIVE_SHIELD_ONLY_HIT_ZERO_HEALTH_DAMAGE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/damage-absorption-result.json').write_text(json.dumps(out,indent=2));t.close()

import time
from uuid import uuid4
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','witch-self-native')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=.5,z=-12.5),
        dict(key='h',species='human_r',x=2.5,z=-12.5)]))
    witch=t.acquire();human=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    action=dict(witch,operation=dict(action_type='use_self_ability',args=dict(ability_id='minecraft:healing')))
    t.step(1,[action],code='ABILITY_UNAVAILABLE');assert t.world['tick']==0
    t.step(61);t.step(1,[dict(human,operation=dict(action_type='attack',args=dict(target_actor_uuid=witch['actor_uuid'])))])
    damaged=t.actor()['health'];assert damaged<t.actor()['max_health']
    potions=t.actor()['skills']['potions'].copy();before=t.world['tick'];request=str(uuid4())
    result=t.step(1,[action],request_id=request)
    assert t.actor()['self_ability']['drinking'] and t.actor()['health']==damaged
    assert t.call('Step',dict(expected_tick=before,n_ticks=1,actions=[action]),request_id=request)==result
    frozen=t.actor()['self_ability'].copy();time.sleep(.3);t.call('Observe')
    assert t.actor()['self_ability']==frozen and t.world['tick']==before+1
    t.step(1,[action],code='COOLDOWN')
    starts=[e for e in t.events() if e['event_type']=='SELF_ABILITY_STARTED']
    assert len(starts)==1 and starts[0]['payload']['request_id']==request
    end=starts[0]['tick']+starts[0]['payload']['native_use_ticks']
    t.advance(end-1);assert t.actor()['self_ability']['drinking'] and t.actor()['health']==damaged
    t.step(1);assert not t.actor()['self_ability']['drinking']
    t.step(1)  # Vanilla instant status effects update on the following entity tick.
    assert t.actor()['health']==t.actor()['max_health']
    assert t.actor()['skills']['potions']==potions
    print('WITCH_NATIVE_HEALING_COOLDOWN_FROZEN_TIMING_RETRY_PASS',end)
finally:t.close()

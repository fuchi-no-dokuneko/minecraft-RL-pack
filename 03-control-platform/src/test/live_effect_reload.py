import json
from effect_probe import EffectProbe,potion,save,assert_origin

t=EffectProbe('b','effect-reload-before-trace')
try:
    weak=potion(kind='long_poison');strong=potion(kind='strong_poison');heal=potion('potion','strong_healing')
    h,v,s=t.setup([weak,strong,heal],third=True)
    weak_tick=t.launch(h,weak);t.step(40)
    weak_state=t.effect(v['actor_uuid'])
    assert weak_state.get('amplifier',0)==0
    strong_tick=t.launch(s,strong,yaw=0);t.step(25)
    before=t.effect(v['actor_uuid']);saved_tick=t.world['tick'];episode=t.world['episode_id']
    assert before['amplifier']==1 and before['hidden_effect'].get('amplifier',0)==0,before
    evidence=before['mc_effect_evidence']
    assert json.loads(evidence['origin'])['source_actor_uuid']==s['actor_uuid']
    assert json.loads(evidence['hidden']['origin'])['source_actor_uuid']==h['actor_uuid']
    save('effect-reload-before',dict(world=t.world,effect=before))
    t=t.restart('effect-reload-after-trace')
    after=t.effect(v['actor_uuid'])
    assert t.world['tick']==saved_tick and t.world['episode_id']==episode
    assert after==before,(before,after)
    save('effect-reload-after',dict(world=t.world,effect=after))
    t.call('SetConfig',dict(mode='SPRINT'))
    t.step(min(1000,before['duration']+130))
    restored=t.effect(v['actor_uuid'])
    assert restored.get('amplifier',0)==0
    assert json.loads(restored['mc_effect_evidence']['origin'])['attack_tick']==weak_tick
    r=t.call('AcquireActor',dict(actor_uuid=v['actor_uuid'],controller_id='effect-heal'))
    v=dict(v,actor_session_id=r['actor_session_id']);t.leases.append(v)
    t.withdraw(v,heal);t.interact(v,'use_item',ticks=35);t.step(60)
    result,events=t.ledger();hits=[e for e in events if e['payload']['actor_uuid']==v['actor_uuid']
        and e['tick']>saved_tick and e['payload']['damage_type']=='magic']
    boosted=[e for e in hits if e['payload']['effect_amplifier']==1]
    resumed=[e for e in hits if e['payload']['effect_amplifier']==0]
    assert_origin(boosted,s['actor_uuid'],strong['item_id'])
    assert_origin(resumed,h['actor_uuid'],weak['item_id'])
    assert all(e['payload']['attack_tick']==strong_tick for e in boosted)
    assert all(e['payload']['attack_tick']==weak_tick for e in resumed)
    assert max(e['tick'] for e in boosted)<min(e['tick'] for e in resumed)
    save('effect-reload-result',dict(status='PASS',saved_tick=saved_tick,
        stronger_hits=len(boosted),resumed_hits=len(resumed),events=hits))
    print('NATIVE_EFFECT_HIDDEN_SOURCE_RELOAD_RESUME_PASS',len(boosted),len(resumed),flush=True)
    t.call('Reset');assert not t.call('GetDamageLedger')['events']
    assert all(not e['nbt'].get('active_effects') for e in t.entities() if 'actor' in e)
finally:t.close()

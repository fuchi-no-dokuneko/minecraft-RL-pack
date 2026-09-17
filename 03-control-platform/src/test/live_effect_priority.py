import json
from effect_probe import EffectProbe,potion,save,assert_origin

t=EffectProbe('b','effect-priority-trace');report=[]
try:
    long=potion(kind='long_poison');short=potion();strong=potion(kind='strong_poison')
    h,v,s=t.setup([long,short,strong],third=True)
    weak_tick=t.launch(h,long);t.step(40)
    strong_tick=t.launch(s,strong,yaw=0);t.step(25)
    before=t.effect(v['actor_uuid'])
    t.launch(h,short);t.step(25)
    after=t.effect(v['actor_uuid']);e=after['mc_effect_evidence']
    assert before['amplifier']==after['amplifier']==1
    assert json.loads(e['origin'])['attack_tick']==strong_tick
    assert json.loads(e['hidden']['origin'])['attack_tick']==weak_tick
    assert json.loads(e['origin'])['source_actor_uuid']==s['actor_uuid']
    assert json.loads(e['hidden']['origin'])['source_actor_uuid']==h['actor_uuid']
    save('effect-priority-state',dict(before=before,after=after))
    report.append(dict(case='rejected_weaker_application',status='PASS',tick=t.world['tick']))
    # Configured item components use the normal storage and player throwing path.
    wither=dict(item_id='minecraft:splash_potion',count=1,components={
        'minecraft:potion_contents':{'custom_effects':[{'id':'minecraft:wither','duration':240,'amplifier':0}]}})
    h,v=t.setup([wither]);tick=t.launch(h,wither);t.step(120)
    result,events=t.ledger();hits=[e for e in events if e['payload']['damage_type']=='wither']
    assert_origin(hits,h['actor_uuid'],wither['item_id'])
    assert any(e['payload']['actor_uuid']==v['actor_uuid'] for e in hits)
    assert all(e['payload']['effect_id']=='minecraft:wither' and e['payload']['attack_tick']==tick for e in hits)
    save('effect-wither',dict(events=events,entities=t.entities()))
    report.append(dict(case='configured_wither_potion',status='PASS',hits=len(hits)))
    save('effect-priority-result',report);print('NATIVE_EFFECT_PRIORITY_AND_WITHER_PASS',flush=True)
finally:t.close()

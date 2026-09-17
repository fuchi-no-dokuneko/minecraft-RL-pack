from effect_probe import EffectProbe,potion,save,assert_origin

t=EffectProbe('b','effect-sources-trace');report=[]
try:
    for item in ('splash_potion','lingering_potion'):
        p=potion(item);sword=dict(item_id='minecraft:diamond_sword',count=1)
        h,v=t.setup([p,sword]);tick=t.launch(h,p)
        t.withdraw(h,sword)
        slot=next(i['slot'] for a in t.world['actors'] if a['actor_uuid']==h['actor_uuid']
            for i in a['inventory'] if i['stack']['item_id']==sword['item_id'])
        t.interact(h,'select_slot',slot=slot);t.step(85)
        result,events=t.ledger();hits=[e for e in events if e['payload']['damage_type']=='magic']
        assert_origin(hits,h['actor_uuid'],p['item_id'])
        assert any(e['payload']['actor_uuid']==v['actor_uuid'] for e in hits)
        assert all(e['payload']['attack_tick']==tick for e in hits)
        save('effect-'+item,dict(events=events,entities=t.entities()))
        report.append(dict(case=item,status='PASS',hits=len(hits),tick=t.world['tick']))
        print(item,'PASS',len(hits),flush=True)
    bow=dict(item_id='minecraft:bow',count=1,components={'minecraft:damage':7})
    arrows=dict(item_id='minecraft:tipped_arrow',count=8,
        components={'minecraft:potion_contents':{'potion':'minecraft:poison'}})
    sword=dict(item_id='minecraft:diamond_sword',count=1)
    h,v=t.setup([bow,arrows,sword],far=True)
    for item in (bow,arrows,sword):t.withdraw(h,item)
    t.interact(h,'use_item',ticks=25,look=dict(yaw=0,pitch=-2))
    t.interact(h,'stop_use');t.interact(h,'select_slot',slot=2);t.step(110)
    result,events=t.ledger();hits=[e for e in events if e['payload']['damage_type']=='magic']
    assert_origin(hits,h['actor_uuid'],'minecraft:bow')
    assert all(e['payload']['weapon_snapshot']['components']['minecraft:damage']==7 for e in hits)
    assert any(e['payload']['damage_type']=='arrow' for e in events)
    save('effect-tipped-arrow',dict(events=events,entities=t.entities()))
    report.append(dict(case='tipped_arrow',status='PASS',hits=len(hits)))
    save('effect-sources-result',report);print('NATIVE_EFFECT_SOURCES_WEAPON_SWITCH_PASS',flush=True)
finally:t.close()

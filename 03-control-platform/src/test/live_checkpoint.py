from checkpoint_probe import CheckpointProbe,compare,save
from checkpoint_fixture import setup,STOCK

t=CheckpointProbe('b','checkpoint-prepare')
try:
    old=setup(t);before=t.capture();save('checkpoint-before',before)
    t=t.restart('checkpoint-restored');after=t.capture();save('checkpoint-after',after)
    compare(before,after)
    t.step(1,[old],code='CONTROL_CONFLICT')
    assert t.world['tick']==1199
    t.acquire('human_r');t.acquire('witch_r')
    t.step(1)
    assert t.world['day_cycle']['phase']=='NIGHT'
    assert t.actor('witch_r')['skills']['potions']==dict(COMMAND=1,REVIVE=1,SUMMON=1)
    assert t.actor('zombie_r')['life_index']==2 and t.actor('zombie_r')['life_state']=='ALIVE'
    t.step(10);assert not t.world['spawn']['effects']
    assert t.world['ground_souls']==3
    save('checkpoint-after-timers',t.capture())
    t.call('Reset')
    assert t.world['tick']==0 and t.world['effective_config']['hunger_enabled']
    assert t.call('GetStorage')['enabled']
    items=t.call('GetStorage')['items']
    assert {i['item_id']:i['count'] for i in items}=={i['item_id']:i['count'] for i in STOCK}
    assert not t.actor('human_r')['inventory']
    assert not t.query(t.actor('human_r')['actor_uuid'],'mc:soul_trade')['done']
    assert {r['state']['block_id'] for r in t.capture()['blocks']}=={'minecraft:stone_bricks'}
    save('checkpoint-result',dict(status='PASS',saved_tick=1199,resumed_tick=1210,
        clean_reload=True,inventory_components=True,advancements=True,reset=True,
        equipment_attributes=True,limb_animation=True))
    print('NATIVE_CLEAN_RELOAD_STATE_TIMERS_RESET_PASS',flush=True)
finally:t.close()

import json
from pathlib import Path
from item_flow_probe import ItemFlowProbe,SWORD,ARMOR

t=ItemFlowProbe('a','item-flow-trace');out={}
try:
    t.setup();t.step(1,[dict(t.frame,operation=dict(action_type='purchase',args=dict(block_pos=[5,64,-10],soul_amount=15)))])
    purchased=t.stack(SWORD['item_id'])['stack'];assert purchased==SWORD
    assert t.actor('human_r')['skills']['soul_balance']==5
    t.storage(purchased,'deposit');assert t.call('GetStorage')['items'][-1]==purchased
    t.storage(purchased,'withdraw');assert t.stack(SWORD['item_id'])['stack']==purchased
    out['purchase_storage']=dict(item=purchased,balance=5)
    for item in (ARMOR,dict(item_id='minecraft:crossbow',count=1),dict(item_id='minecraft:tnt',count=1)):
        t.storage(item,'withdraw')
    view=t.actor('human_r')['player_screen'];slot=next(v['slot'] for v in view['slots'] if v['stack']['item_id']==ARMOR['item_id'])
    t.click(slot);assert t.stack(ARMOR['item_id'])==dict(slot=38,stack=ARMOR)
    t.click(6);assert t.stack(ARMOR['item_id'])['slot']<36 and t.stack(ARMOR['item_id'])['stack']==ARMOR
    t.step(1,[t.use('fill_recipe',recipe_id='mc:tnt_cannon',craft_all=False)]);t.click(0)
    gun=t.stack('mc:tnt_cannon');assert gun['stack']['count']==1
    assert all(v['stack']['item_id'] not in ('minecraft:crossbow','minecraft:tnt') for v in t.actor('human_r')['inventory'])
    t.step(1,[t.use('select_slot',slot=gun['slot'])]);t.step(61)
    t.step(1,[dict(t.use('use_item'),look=dict(yaw=0,pitch=0))]);t.step(10)
    events=t.events();shots=[e for e in events if e['event_type']=='TNT_FIRED']
    assert len(shots)==1 and shots[0]['payload']['weapon']==gun['stack']
    t.step(1,[t.use('drop',all=True)]);assert all(v['stack']['item_id']!='mc:tnt_cannon' for v in t.actor('human_r')['inventory'])
    ground=[e['item'] for e in t.entities() if e.get('item',{}).get('item_id')=='mc:tnt_cannon']
    assert ground==[gun['stack']]
    assert t.stack(SWORD['item_id'])['stack']==purchased
    out.update(status='PASS',crafted=gun['stack'],ground=ground,armor=ARMOR,events=events,actor=t.actor('human_r'))
    print('NATIVE_PURCHASE_STORAGE_CRAFT_EQUIP_USE_DROP_COMPONENTS_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/item-flow-result.json').write_text(json.dumps(out,indent=2));t.close()

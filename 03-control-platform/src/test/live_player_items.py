from live_session import LiveWorld

t=LiveWorld("b","player-items-native")
stock=[dict(item_id="minecraft:crossbow",count=1),dict(item_id="minecraft:tnt",count=1),
       dict(item_id="minecraft:iron_chestplate",count=1,components={"minecraft:damage":4})]
try:
    t.call("Reset",dict(scene="gameplay",config=dict(initial_stock=stock),actors=[dict(key="r",species="human_r",x=.5,z=-12.5)]))
    f=t.acquire("human_r")
    def interact(operation_id,**args):
        return t.step(1,[dict(f,operation=dict(action_type="player_interact",args=dict(operation_id=operation_id,**args)))])
    def slot(n,action="PICKUP"):
        interact("slot_click",slot=n,button=0,slot_action=action)
    for item in stock:
        t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=item)))])
    slot(36);slot(1);slot(37);slot(2)
    screen=t.actor("human_r")["player_screen"]
    assert any(s["slot"]==0 and s["stack"]["item_id"]=="mc:tnt_cannon" for s in screen["slots"]),screen
    slot(0,"QUICK_MOVE")
    inventory=t.actor("human_r")["inventory"]
    assert sum(s["stack"]["count"] for s in inventory if s["stack"]["item_id"]=="mc:tnt_cannon")==1
    assert not any(s["stack"]["item_id"] in ("minecraft:tnt","minecraft:crossbow") for s in inventory)
    slot(38,"QUICK_MOVE")
    armor=next(s for s in t.actor("human_r")["player_screen"]["slots"] if s["slot"]==6)
    assert armor["stack"]["components"]["minecraft:damage"]==4
    slot(6,"QUICK_MOVE")
    assert not any(s["slot"]==6 for s in t.actor("human_r")["player_screen"]["slots"])
    interact("close_container")
    t.step(1,[dict(f,operation=dict(action_type="player_interact",args=dict(operation_id="creative")))],code="ACTION_UNSUPPORTED")
    print("PLAYER_CRAFT_EQUIP_UNEQUIP_COMPONENTS_PASS",t.actor("human_r")["inventory"])
finally:t.close()

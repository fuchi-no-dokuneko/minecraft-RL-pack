from advancement_fixture import AdvancementWorld

t=AdvancementWorld("b","advancements-native")
table=dict(item_id="minecraft:crafting_table",count=1)
gun=dict(item_id="mc:tnt_cannon",count=1)
try:
    actors=[dict(key="a",species="human_r",x=-10,z=-14),
            dict(key="b",species="human_r",x=3,z=-8,souls=5),
            dict(key="s",species="human_s",x=12,z=-14),
            dict(key="w",species="witch_r",x=-14,z=-14)]
    t.call("Reset",dict(scene="gameplay",actors=actors,config=dict(initial_stock=[table,gun],tnt_break_blocks=False)))
    a,b,s,w=[v["actor_uuid"] for v in t.world["actors"]]
    fa,fb=t.control(a),t.control(b)
    t.item(fa,table)
    assert t.query(a,"minecraft:story/root")["done"]
    assert not t.query(b,"minecraft:story/root")["done"]
    t.step(1,[dict(fb,operation=dict(action_type="trade_souls",args=dict(recipient_actor_uuid=a,amount=1)))])
    before=t.query(b,"mc:soul_trade")
    assert before["done"] and before["completed_tick"]==t.world["tick"],before
    assert not t.query(a,"mc:soul_trade")["done"]
    assert not t.query(s,"mc:soul_trade")["done"]
    t.call("GetAdvancements",dict(actor_uuid=w),code="ACTOR_KIND_UNSUPPORTED")
    old=dict(fb)
    new=t.call("TransferActor",dict(fb,next_controller_id="rl"))
    fb["actor_session_id"]=new["actor_session_id"]
    t.step(1,[old],code="CONTROL_CONFLICT")
    assert t.query(b,"mc:soul_trade")==before
    t.respawn(fb,code="ACTOR_ALIVE")
    t.item(fb,gun);t.step(61)
    t.step(5,[dict(fb,look=dict(yaw=0,pitch=0),operation=dict(action_type="fire_tnt",args={}))])
    if next(v for v in t.world["actors"] if v["actor_uuid"]==b)["life_state"]=="ALIVE":
        t.step(21)
        t.step(5,[dict(fb,operation=dict(action_type="fire_tnt",args={}))])
    dead=next(v for v in t.world["actors"] if v["actor_uuid"]==b)
    assert dead["life_state"]=="DEAD",dead
    t.step(1,[fb],code="ACTOR_DEAD")
    t.respawn(fb)
    live=next(v for v in t.world["actors"] if v["actor_uuid"]==b)
    assert live["life_state"]=="ALIVE" and live["life_index"]==2,live
    assert live["simulation_updates"]==dead["simulation_updates"]+1
    assert t.query(b,"mc:soul_trade")==before
    events=t.call("GetEvents")["events"]
    rewards=[e for e in events if e["event_type"]=="ADVANCEMENT_COMPLETED" and e["payload"]["advancement_id"]=="mc:soul_trade"]
    assert len(rewards)==1 and rewards[0]["payload"]["reward_experience"]==5,rewards
    t.call("Reset")
    assert not t.query(a,"minecraft:story/root")["done"]
    assert not t.query(b,"mc:soul_trade")["done"]
    print("NATIVE_ADVANCEMENTS_HANDOFF_RESPAWN_RESET_PASS")
finally:t.close()

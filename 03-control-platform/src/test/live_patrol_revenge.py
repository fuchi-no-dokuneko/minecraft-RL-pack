from patrol_fixture import PatrolWorld

t=PatrolWorld("b","patrol-revenge")
try:
    t.call("Reset",dict(scene="gameplay",actors=[dict(key="r",species="human_r",x=.5,z=-15),
        dict(key="s",species="human_s",x=.5,z=-13.5)]))
    t.call("SetConfig",dict(mode="SPRINT"))
    f=t.acquire("human_r");sid=t.actor("human_s")["actor_uuid"]
    t.patrol(f,[(.5,-13.5)],False);t.step(61)
    assert t.actor("human_s")["patrol"]["state"]=="DWELL"
    t.step(2,[dict(f,operation=dict(action_type="attack",args=dict(target_actor_uuid=sid)))])
    s=t.actor("human_s")
    assert s["patrol"]["state"]=="COMBAT" and s["patrol"]["target_actor_uuid"]==f["actor_uuid"],s
    t.step(400)
    events=t.events()
    assert any(e["event_type"]=="DAMAGE" and e["payload"]["source_actor_uuid"]==sid for e in events)
    assert t.actor("human_r")["life_state"]=="DEAD"
    assert any(e["event_type"]=="PATROL_STATE" and e["payload"]["state"]=="RETURN" for e in events)
    print("PATROL_RETALIATION_NATIVE_ATTACK_RETURN_PASS")
finally:t.close()

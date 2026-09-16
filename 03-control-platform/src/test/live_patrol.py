from patrol_fixture import PatrolWorld

t=PatrolWorld("b","patrol-native")
try:
    f=t.reset();t.call("SetConfig",dict(mode="SPRINT"));t.patrol(f);t.step(500)
    events=t.events()
    arrivals=[e for e in events if e["event_type"]=="PATROL_ARRIVED"]
    assert [e["payload"]["waypoint_index"] for e in arrivals[:6]]==[0,1,2,0,1,2],arrivals
    departures=[e for e in events if e["event_type"]=="PATROL_STATE" and e["payload"]["state"]=="PATROL"]
    assert all(d["tick"]-a["tick"]==20 for a,d in zip(arrivals,departures)),(arrivals,departures)
    updates=t.actor("human_s")["simulation_updates"]
    t.call("Observe");assert t.actor("human_s")["simulation_updates"]==updates
    t.step(100);assert t.actor("human_s")["simulation_updates"]==updates+100
    t.call("AcquireActor",dict(actor_uuid=t.actor("human_s")["actor_uuid"],controller_id="rl"),code="ACTOR_KIND_UNSUPPORTED")
    t.call("Reset",dict(config=dict(scene_blocks=[dict(x=x,y=y,z=-13,block="minecraft:stone")
        for x in range(-16,16) for y in range(64,68)])))
    t.patrol(f,[(-10.5,-10.5)],False);t.step(100)
    s=t.actor("human_s")["patrol"]
    assert s["path_status"]=="PATH_BLOCKED" and len(s["waypoints"])==1,s
    assert not t.world["tnt_projectiles"]
    print("PATROL_THREE_POINTS_DWELL_QUOTA_BLOCKED_PASS")
finally:t.close()

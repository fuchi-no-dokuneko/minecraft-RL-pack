from live_session import LiveWorld

t=LiveWorld("b","tnt-native")
gun=dict(item_id="mc:tnt_cannon",count=1)
try:
    hits=[]
    for speed in (2,8):
        t.call("Reset",dict(scene="gameplay",config=dict(initial_stock=[gun],tnt_speed_blocks_per_tick=speed,
            tnt_break_blocks=False),actors=[dict(key="r",species="human_r",x=3,z=-14.5),
            dict(key="s1",species="human_s",x=3,z=-12),dict(key="s2",species="human_s",x=3,z=-10)]))
        f=t.acquire("human_r")
        t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=gun)))])
        t.step(61)  # Vanilla server-player spawn invulnerability must expire.
        before=t.actor("human_r")["position"]
        t.step(1,[dict(f,look=dict(yaw=0,pitch=0),operation=dict(action_type="fire_tnt",args={}))])
        assert t.actor("human_r")["position"]==before
        t.step(1,[dict(f,operation=dict(action_type="fire_tnt",args={}))],code="COOLDOWN")
        t.step(10)
        events=t.call("GetEvents")["events"]
        hit=[e for e in events if e["event_type"]=="TNT_HIT"]
        assert len(hit)==1 and hit[0]["payload"]["hit_kind"]=="BLOCK",hit
        hits.append(hit[0]["payload"]["position"])
        assert abs(hit[0]["payload"]["travelled"]-8.5)<1e-6
        assert any(e["event_type"]=="DAMAGE" and e["payload"]["source_actor_uuid"]==f["actor_uuid"] for e in events)
        t.call("ReleaseActor",dict(f,next_mode="EXTERNAL_WAIT"));t.leases.remove(f)
    assert hits[0]==hits[1],hits
    t.call("Reset",dict(scene="gameplay",config=dict(initial_stock=[gun]),actors=[dict(key="r",species="human_r",x=.5,z=-12.5)]))
    f=t.acquire("human_r")
    t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=gun)))])
    t.step(100,[dict(f,look=dict(yaw=0,pitch=-90),operation=dict(action_type="fire_tnt",args={}))])
    removed=[e for e in t.call("GetEvents")["events"] if e["event_type"]=="TNT_REMOVED"]
    assert len(removed)==1 and removed[0]["payload"]["reason"]=="RANGE" and removed[0]["payload"]["travelled"]==100,removed
    print("TNT_LIVING_PASS_SWEEP_RANGE_COOLDOWN_PASS",hits)
finally:t.close()

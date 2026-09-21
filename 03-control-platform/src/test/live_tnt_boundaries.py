from live_session import LiveWorld

t=LiveWorld("b","tnt-boundaries")
gun=dict(item_id="mc:tnt_cannon",count=1)
try:
    for endpoint in (True,False):
        cfg=dict(initial_stock=[gun],tnt_speed_blocks_per_tick=8,tnt_break_blocks=False)
        actors=[dict(key="r",species="human_r",x=0 if endpoint else 3,z=-12.5 if endpoint else -8)]
        if endpoint:cfg["scene_blocks"]=[dict(x=100,y=65,z=-13,block="minecraft:stone")]
        else:actors.append(dict(key="s",species="human_s",x=4,z=-8))
        t.call("Reset",dict(scene="gameplay",config=cfg,actors=actors))
        f=t.acquire("human_r")
        t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=gun)))])
        t.step(61)
        t.step(20,[dict(f,look=dict(yaw=-90 if endpoint else 0,pitch=0),operation=dict(action_type="fire_tnt",args={}))])
        events=t.call("GetEvents")["events"]
        hit=[e for e in events if e["event_type"]=="TNT_HIT"]
        assert len(hit)==1,events
        if endpoint:
            assert abs(hit[0]["payload"]["travelled"]-100)<1e-6,hit
        else:
            damage=[e["payload"] for e in events if e["event_type"]=="DAMAGE"
                and e["payload"].get("request_id")==hit[0]["payload"]["request_id"]]
            assert {d["actor_uuid"] for d in damage}=={a["actor_uuid"] for a in t.world["actors"]},damage
            assert all(d["source_actor_uuid"]==f["actor_uuid"] and d["weapon_snapshot"]["item_id"]=="mc:tnt_cannon" for d in damage),damage
        t.call("ReleaseActor",dict(f,next_mode="EXTERNAL_WAIT"));t.leases.remove(f)
    print("TNT_INCLUSIVE_ENDPOINT_SELF_FRIENDLY_DAMAGE_PASS")
finally:t.close()

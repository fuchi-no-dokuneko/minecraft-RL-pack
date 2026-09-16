from live_session import LiveWorld

t=LiveWorld("b","tnt-objects")
gun=dict(item_id="mc:tnt_cannon",count=1)
try:
    for target in ("armor_stand","minecart"):
        item=dict(item_id="minecraft:"+target,count=1)
        cfg=dict(initial_stock=[item,gun],tnt_break_blocks=False,tnt_damage_scale=0)
        if target=="minecart":cfg["scene_blocks"]=[dict(x=0,y=64,z=-10,block="minecraft:rail")]
        t.call("Reset",dict(scene="gameplay",config=cfg,actors=[dict(key="r",species="human_r",x=.5,z=-12.5)]))
        f=t.acquire("human_r")
        for obj in (item,gun):
            t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=obj)))])
        def interact(op,**args):
            t.step(1,[dict(f,operation=dict(action_type="player_interact",args=dict(operation_id=op,**args)))])
        interact("interact_block",x=0,y=64 if target=="minecart" else 63,z=-10,face="UP")
        interact("select_slot",slot=1)
        t.step(1,[dict(f,look=dict(yaw=0,pitch=20 if target=="minecart" else 0),operation=dict(action_type="fire_tnt",args={}))])
        t.step(5)
        events=t.call("GetEvents")["events"]
        hits=[e for e in events if e["event_type"]=="TNT_HIT"]
        assert len(hits)==1 and hits[0]["payload"]["hit_kind"]=="ENTITY",hits
        t.call("ReleaseActor",dict(f,next_mode="EXTERNAL_WAIT"));t.leases.remove(f)
    print("TNT_ARMOR_STAND_MINECART_COLLISION_PASS")
finally:t.close()

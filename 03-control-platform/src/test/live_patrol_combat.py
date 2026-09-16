from patrol_fixture import PatrolWorld

t=PatrolWorld("b","patrol-combat")
sword=dict(item_id="minecraft:iron_sword",count=1)
try:
    t.call("Reset",dict(scene="gameplay",config=dict(initial_stock=[sword],day_minutes=1/1200,night_minutes=[1]),actors=[
        dict(key="r",species="human_r",x=3.5,z=-15),dict(key="s",species="human_s",x=3.5,z=-12.5)]))
    t.call("SetConfig",dict(mode="SPRINT"))
    f=t.acquire("human_r");sid=t.actor("human_s")["actor_uuid"]
    t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=sword)))])
    t.step(1,[dict(f,look=dict(yaw=0,pitch=0),operation=dict(action_type="player_interact",args=dict(operation_id="drop")))])
    t.patrol(f,[(3.5,-11.5)],False);t.step(100)
    assert any(i["stack"]["item_id"]=="minecraft:iron_sword" for i in t.actor("human_s")["inventory"]),t.actor("human_s")
    region=dict(region_id="ambush",priority=0,region=dict(dimension_id="minecraft:overworld",
        xmin=5,ymin=64,zmin=-15,xmax=7,ymax=66,zmax=-12),multipliers={},cap=dict(zombie_r=1))
    t.call("SetSpawnConfig",dict(config=dict(global_spawn_rate=dict(zombie_r=1200),
        world_cap=dict(zombie_r=1),spawn_regions=[region])))
    for _ in range(60):
        t.step(10)
        if any(a["species"]=="zombie_r" for a in t.world["actors"]):break
    assert any(a["species"]=="zombie_r" for a in t.world["actors"]),t.world["spawn"]
    t.call("SetSpawnConfig",dict(config=dict(global_spawn_rate=dict(zombie_r=0))))
    t.step(300)
    events=t.events()
    attacks=[e for e in events if e["event_type"]=="PATROL_ATTACK"]
    assert attacks and attacks[0]["payload"]["item"]["item_id"]=="minecraft:iron_sword",attacks
    states=[e["payload"]["state"] for e in events if e["event_type"]=="PATROL_STATE"]
    assert "COMBAT" in states and "RETURN" in states,states
    assert t.actor("human_s")["life_state"]=="ALIVE"
    assert not any(e["event_type"]=="TNT_FIRED" for e in events)
    print("PATROL_SWORD_HOSTILE_COMBAT_RETURN_PASS")
finally:t.close()

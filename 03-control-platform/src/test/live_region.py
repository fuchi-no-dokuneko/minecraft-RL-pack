from live_session import LiveWorld

t=LiveWorld("b","region-native")
region=dict(dimension_id="minecraft:overworld",xmin=-2,ymin=63,zmin=-14,xmax=6,ymax=67,zmax=-7)
try:
    apple=dict(item_id="minecraft:apple",count=3)
    t.call("Reset",dict(scene="gameplay",config=dict(initial_stock=[apple],scene_blocks=[
        dict(x=0,y=64,z=-10,block="minecraft:chest"),dict(x=4,y=64,z=-10,block="minecraft:water")]),
        actors=[dict(key="r",species="human_r",x=.5,z=-12.5)]))
    f=t.acquire("human_r")
    t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=apple)))])
    def action(**args):t.step(1,[dict(f,operation=dict(action_type="player_interact",args=args))])
    action(operation_id="interact_block",x=0,y=64,z=-10,face="NORTH")
    action(operation_id="slot_click",slot=54,button=0,slot_action="QUICK_MOVE")
    action(operation_id="close_container")
    t.call("SetConfig",dict(mode="PLAY"))
    first=t.call("GetRegionSnapshot",dict(region=region,page_size=13,fields=["blocks","containers","scheduled_updates","living_entities"],
        required_fields=["blocks","containers","scheduled_updates"]))
    rows=list(first["records"]);page=first
    while page["next_cursor"] is not None:
        page=t.call("GetRegionSnapshot",dict(snapshot_id=first["snapshot_id"],cursor=page["next_cursor"],page_size=13))
        assert page["snapshot_id"]==first["snapshot_id"] and page["tick"]==first["tick"]
        rows.extend(page["records"])
    t.call("SetConfig",dict(mode="FROZEN"))
    assert len(rows)==first["total_records"]
    chest=next(r for r in rows if r["kind"]=="block" and r["position"]==[0,64,-10])
    assert chest["container"]["Items"][0]["id"]=="minecraft:apple",chest
    assert chest["container"]["Items"][0]["count"]==3,chest
    assert any(r["kind"]=="scheduled_update" and r["source"]=="fluid" for r in rows)
    assert any(r["kind"]=="entity" and r.get("actor",{}).get("actor_uuid")==f["actor_uuid"] for r in rows)
    t.call("GetRegionSnapshot",dict(snapshot_id=first["snapshot_id"],required_fields=["module_state"]),code="OBSERVATION_UNAVAILABLE")
    t.call("GetRegionSnapshot",dict(fields=["unknown"]),code="FIELD_UNKNOWN")
    t.call("GetRegionSnapshot",dict(expected_tick=t.world["tick"]+1),code="TICK_CONFLICT")
    print("REGION_CONTAINER_PAGES_SCHEDULED_GAPS_PASS",first["tick"],t.world["tick"],len(rows),first["coverage"])
finally:t.close()

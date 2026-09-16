from live_session import LiveWorld
from mc_contracts.catalog import catalog

t=LiveWorld("b","capabilities-native")
try:
    before=t.call("Observe")["observation"]
    registered=t.call("GetCapabilities")
    assert len(registered["modules"])==8 and "camera" not in registered["modules"]
    ids={c["capability_id"] for c in registered["capabilities"]}
    assert ids=={c["capability_id"] for c in catalog() if not c.get("requires_camera")}
    after=t.call("Observe")["observation"]
    assert before["tick"]==after["tick"] and before["actors"]==after["actors"]
    t.call("Observe",dict(observation=dict(rgb=True,camera_id="uat")),code="FEATURE_DISABLED")
    stock=[dict(item_id="minecraft:iron_sword",count=1)]
    t.call("Reset",dict(scene="gameplay",actors=[dict(key="r",species="human_r",x=0,z=-14)],config=dict(initial_stock=stock)))
    f=t.acquire("human_r")
    result=t.call("SetFeature",dict(feature_id="shared_storage",enabled=False))
    assert result["applied_tick"]==0
    inactive=t.call("GetCapabilities")
    assert "economy.storage" not in {c["capability_id"] for c in inactive["capabilities"]}
    action=dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=stock[0])))
    t.step(1,[action],code="FEATURE_DISABLED")
    assert t.call("GetStorage")["total_items"]==1
    t.call("SetFeature",dict(feature_id="shared_storage",enabled=True))
    assert "economy.storage" in {c["capability_id"] for c in t.call("GetCapabilities")["capabilities"]}
    t.step(1,[action]);assert t.actor("human_r")["inventory"][0]["stack"]["item_id"]=="minecraft:iron_sword"
    print("NATIVE_CONTROL_COMPOSITION_CAPABILITY_ACTIVATION_PASS")
finally:t.close()

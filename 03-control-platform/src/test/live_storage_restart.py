from live_session import LiveWorld

t=LiveWorld("b","storage-restart")
try:
    page=t.call("GetStorage",dict(page_size=256))
    assert page["total_items"]==10000 and page["enabled"] is False,page
    assert page["items"][0]["components"]["minecraft:custom_data"]["record"]==0
    t.call("Reset")
    page=t.call("GetStorage",dict(page_size=256))
    assert page["total_items"]==10000 and page["enabled"] is True,page
    print("STORAGE_RESTART_AND_BASELINE_PASS",t.world["world_uuid"],t.world["incarnation"])
    t.call("Reset",dict(scene="gameplay",actors=[dict(key="witch",species="witch_r",x=.5,z=-10.5)]))
finally:t.close()

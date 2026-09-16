from live_session import LiveWorld

t=LiveWorld("b","storage-pages")
try:
    initial=[dict(item_id="minecraft:paper",count=1,components={"minecraft:custom_data":{"record":i}}) for i in range(10000)]
    t.call("Reset",dict(scene="gameplay",seed=11,config=dict(initial_stock=initial),
        actors=[dict(key="a",species="human_r",x=-3,z=-12)]))
    first=t.call("GetStorage",dict(page_size=256))
    items=list(first["items"]);cursor=first["next_cursor"]
    while cursor is not None:
        page=t.call("GetStorage",dict(snapshot_id=first["snapshot_id"],cursor=cursor,page_size=256))
        assert page["snapshot_id"]==first["snapshot_id"] and page["tick"]==0
        items.extend(page["items"]);cursor=page["next_cursor"]
    assert len(items)==10000 and [i["components"]["minecraft:custom_data"]["record"] for i in items]==list(range(10000))
    t.call("SetConfig",dict(shared_storage_enabled=False))
    print("STORAGE_10000_COMPONENT_RECORDS_PASS",len(items),"distinct_item_ids=1")
finally:t.close()

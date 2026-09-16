from live_session import LiveWorld

t=LiveWorld("b","materials-native")
region=dict(dimension_id="minecraft:overworld",xmin=2,ymin=64,zmin=-6,xmax=5,ymax=67,zmax=-5)
try:
    t.call("Reset",dict(scene="castle_smoke",seed=11))
    def blocks():
        page=t.call("GetRegionSnapshot",dict(region=region,fields=["blocks"],required_fields=["blocks"]))
        return {tuple(r["position"]):r["state"]["block_id"] for r in page["records"]}
    original=blocks();source="minecraft:stone_bricks"
    assert len(original)==9 and set(original.values())=={source}
    for target in ("minecraft:oak_planks","minecraft:deepslate_tiles"):
        changed=t.call("ReplaceMaterials",dict(mapping={source:target}))
        assert changed["replaced"][source]==1985 and changed["structure_total"]==1985
        current=blocks();assert current.keys()==original.keys() and set(current.values())=={target}
        source=target
    t.call("ReplaceMaterials",dict(mapping={source:"minecraft:air"}),code="CONFIG_INVALID")
    assert set(blocks().values())=={source}
    t.call("Reset")
    assert blocks()==original
    print("MATERIAL_TWO_MAPPINGS_COUNTS_RESET_PASS",len(original))
finally:t.close()

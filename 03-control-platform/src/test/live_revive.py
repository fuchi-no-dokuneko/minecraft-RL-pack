from live_session import LiveWorld

t = LiveWorld("b", "live-revive")
try:
    actors = [dict(key="witch_r",species="witch_r",x=.5,z=-15)]
    kinds = ["skeleton_r","zombie_r","creeper_r","witch_r"]
    for i,kind in enumerate(kinds):
        actors.append(dict(key=f"target-{i}",species=kind,x=-3+i*2,z=-9,dead=True))
    t.call("Reset", dict(scene="gameplay",seed=11,actors=actors,config={"pickup_species":[]}))
    assert len(t.world["deaths"]) == 4
    assert t.world["ground_souls"] == 4
    old = {a["actor_uuid"]:a for a in t.world["actors"]}
    t.call("SetConfig", {"mode":"SPRINT"})
    frame = t.acquire()
    frame["operation"] = dict(action_type="cast_potion",args=dict(potion_kind="REVIVE",launch_direction=dict(x=0,y=-.6,z=.8)))
    t.step(20,[frame])
    revived = [a for a in t.world["actors"] if a["actor_uuid"] != frame["actor_uuid"]]
    assert len(revived) == 4
    for a in revived:
        assert a["life_index"] == 2 and a["life_state"] == "ALIVE", a
        assert a["entity_uuid"] != old[a["actor_uuid"]]["entity_uuid"]
        assert a["health"] == a["max_health"], a
    assert t.world["ground_souls"] == 4
    assert all(d["status"] == "REVIVED" for d in t.world["deaths"])
    assert sum(v["successes"] for k,v in t.world["spawn"]["ledger"].items() if k.startswith("REVIVE:"))==4
    print("FOUR_SPECIES_REVIVE_AND_SOUL_PRESERVATION_PASS")
finally:
    t.close()

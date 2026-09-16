from live_session import LiveWorld

t = LiveWorld("b", "live-game-time")
try:
    actors = [dict(key="witch_r",species="witch_r",x=.5,z=-15),
              dict(key="dead-zombie",species="zombie_r",x=5,z=-11,dead=True)]
    t.call("Reset", dict(scene="gameplay",seed=11,actors=actors,config=dict(
        day_minutes=1,night_minutes=[1,2],initial_potions=0,revive_cd_ticks=20,pickup_species=[])))
    t.call("SetConfig", {"mode":"SPRINT"})
    t.acquire()
    t.step(20)
    assert t.world["deaths"][0]["schedule"] == "WAIT_NIGHT"
    t.step(1179)
    assert set(t.actor()["skills"]["potions"].values()) == {0}
    t.step(1)
    assert set(t.actor()["skills"]["potions"].values()) == {1}
    assert t.world["deaths"][0]["status"] == "REVIVED"
    assert t.world["day_cycle"]["phase"] == "NIGHT"
    for ticks,phase in [(1200,"DAY"),(1200,"NIGHT"),(2400,"DAY"),(1200,"NIGHT"),(2400,"DAY")]:
        t.step(ticks)
        assert t.world["day_cycle"]["phase"] == phase
        assert t.world["day_cycle"]["phase_elapsed_ticks"] == 0
        assert set(t.actor()["skills"]["potions"].values()) == {2}
    events=t.call("GetEvents", {"after":0})["events"]
    transitions=[(e["tick"],e["payload"]["phase"]) for e in events if e["event_type"]=="PHASE_CHANGED"]
    assert transitions == [(1200,"NIGHT"),(2400,"DAY"),(3600,"NIGHT"),(6000,"DAY"),(7200,"NIGHT"),(9600,"DAY")], transitions
    assert sum(e["event_type"] == "REVIVED" for e in events) == 1
    print("REFILL_NIGHT_LIST_AND_WAIT_NIGHT_PASS", transitions)
finally:
    t.close()

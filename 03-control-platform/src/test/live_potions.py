from uuid import uuid4
from live_session import LiveWorld

t = LiveWorld("b", "live-potions")
try:
    t.call("Reset", dict(scene="gameplay", seed=11, actors=[dict(key="witch_r", species="witch_r", x=.5, z=-14.5)]))
    t.call("SetConfig", {"mode":"SPRINT"})
    frame = t.acquire()
    frame["operation"] = dict(action_type="cast_potion", args=dict(potion_kind="SUMMON", launch_direction=dict(x=0,y=-.6,z=.8)))
    request = str(uuid4())
    result = t.step(20, [frame], request_id=request)
    assert t.actor()["skills"]["potions"]["SUMMON"] == 0
    spawned = [a for a in t.world["actors"] if a["species"] != "witch_r"]
    assert len(spawned) == 3, t.world
    assert {a["species"] for a in spawned} <= {"skeleton_r","zombie_r","creeper_r"}
    retry = t.call("Step", dict(expected_tick=0, n_ticks=20, actions=[frame]), request_id=request)
    assert retry == result
    t.step(1, [frame], code="INSUFFICIENT_RESOURCE")
    assert t.world["tick"] == 20
    records = t.call("GetEvents", {"after":0})["events"]
    assert sum(e["event_type"] == "POTION_THROW" for e in records) == 1
    assert sum(e["event_type"] == "SPAWN" for e in records) == 3
    assert sum(v["successes"] for k,v in t.world["spawn"]["ledger"].items() if k.startswith("SUMMON:"))==3
    print("NATIVE_POTION_SUMMON_AND_RETRY_PASS")
finally:
    t.close()

from uuid import uuid4
from live_session import LiveWorld

t=LiveWorld("a","birth-native")
try:
    def reset(balance=10,seed=11):
        t.call("Reset",dict(scene="gameplay",seed=seed,actors=[
            dict(key="human_r",species="human_r",x=-4.5,z=-12.5,souls=balance)]))
    reset(20)
    frame=t.acquire("human_r")
    action=dict(frame,operation=dict(action_type="reproduce",args=dict(block_pos=[-5,64,-10])))
    request_id=str(uuid4())
    args=dict(expected_tick=0,n_ticks=1,actions=[action])
    for _ in range(3):t.call("Step",args,request_id=request_id)
    child=t.actor("human_s")
    assert t.actor("human_r")["skills"]["soul_balance"]==10
    assert len(t.world["actors"])==2 and len(t.world["transactions"])==1
    assert child["actor_uuid"]!=frame["actor_uuid"]
    reset(9)
    t.step(1,[action],code="INSUFFICIENT_RESOURCE")
    t.call("Observe")
    assert t.world["tick"]==0 and t.actor("human_r")["skills"]["soul_balance"]==9
    ids=set()
    for i in range(100):
        reset(seed=11+i)
        t.step(1,[action])
        child=t.actor("human_s")
        assert child["max_health"] in (20,24) and child["attack_damage"] in (1,2) and child["armor"] in (0,2)
        assert t.actor("human_r")["skills"]["soul_balance"]==0
        assert child["inventory"]==[] and child["skills"]["soul_balance"]==0
        ids.add(child["actor_uuid"])
    assert len(ids)==100
    print("BIRTH_100_POOLS_COST_RETRY_PASS")
finally:t.close()

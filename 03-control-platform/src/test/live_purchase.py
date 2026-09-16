from uuid import uuid4
from live_session import LiveWorld

t=LiveWorld("a","purchase-native")
try:
    def reset(balance):
        t.call("Reset",dict(scene="gameplay",seed=11,actors=[
            dict(key="human_r",species="human_r",x=5.5,z=-12.5,souls=balance)]))
    reset(60)
    frame=t.acquire("human_r")
    def action(amount):
        return dict(frame,operation=dict(action_type="purchase",args=dict(block_pos=[5,64,-10],soul_amount=amount)))
    for amount,bucket in ((15,"iron"),(20,"diamond"),(25,"diamond")):
        args=dict(expected_tick=t.world["tick"],n_ticks=1,actions=[action(amount)])
        key=str(uuid4())
        for _ in range(3):t.call("Step",args,request_id=key)
        event=t.world["transactions"][-1]["payload"]
        assert event["bucket_id"]==bucket and event["resource_delta"]==-amount
        assert event["item_delta"]["item_id"].startswith("minecraft:"+bucket+"_")
    assert t.actor("human_r")["skills"]["soul_balance"]==0
    assert len(t.actor("human_r")["inventory"])==3
    reset(9)
    t.step(1,[action(5)],code="NO_BUCKET")
    t.step(1,[action(10)],code="INSUFFICIENT_RESOURCE")
    t.call("Observe")
    assert t.actor("human_r")["skills"]["soul_balance"]==9 and t.world["tick"]==0
    reset(400)
    for _ in range(36):t.step(1,[action(10)])
    before=t.actor("human_r")
    t.step(1,[action(10)],code="NO_CAPACITY")
    t.call("Observe")
    assert t.actor("human_r")["inventory"]==before["inventory"]
    assert t.actor("human_r")["skills"]["soul_balance"]==40
    print("PURCHASE_BUCKETS_RETRY_CAPACITY_PASS")
finally:t.close()

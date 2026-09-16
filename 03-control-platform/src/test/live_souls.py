from live_session import LiveWorld

t=LiveWorld("b","live-soul-transfer")
try:
    actors=[dict(key="witch_r",species="witch_r",x=.5,z=-14,souls=5),
            dict(key="human_r",species="human_r",x=8,z=-14)]
    t.call("Reset",dict(scene="gameplay",actors=actors))
    t.call("SetConfig",{"mode":"SPRINT"})
    witch=t.acquire();human=t.actor("human_r")
    witch["operation"]=dict(action_type="trade_souls",args=dict(recipient_actor_uuid=human["actor_uuid"],amount=3))
    t.step(1,[witch])
    assert t.actor()["skills"]["soul_balance"]==2
    assert t.actor("human_r")["skills"]["soul_balance"]==3
    witch["operation"]=dict(action_type="trade_souls",args=dict(recipient_actor_uuid=witch["actor_uuid"],amount=2))
    t.step(1,[witch])
    assert t.actor()["skills"]["soul_balance"]==2
    witch["operation"]=dict(action_type="drop_souls",args=dict(amount=2))
    t.step(10,[witch])
    total=t.world["ground_souls"]+sum(a["skills"]["soul_balance"] for a in t.world["actors"])
    assert total==5,total
    witch["operation"]=dict(action_type="drop_souls",args=dict(amount=50))
    t.step(1,[witch],code="INSUFFICIENT_RESOURCE")
    print("NATIVE_SOUL_TRANSFER_CONSERVATION_PASS",total)
finally:t.close()

from live_session import LiveWorld

t=LiveWorld("a","economy-atomic")
try:
    def actors(second):
        return [dict(key="a",species="human_r",x=-4.5,z=-12.5,souls=10),
                dict(key="b",species="human_r",x=-2.5,z=-9.5,souls=second)]
    t.call("Reset",dict(scene="gameplay",seed=11,actors=actors(9)))
    frames=[]
    for a in t.world["actors"]:
        r=t.call("AcquireActor",dict(actor_uuid=a["actor_uuid"],controller_id="atomic"))
        lease=dict(actor_uuid=a["actor_uuid"],actor_session_id=r["actor_session_id"])
        t.leases.append(lease)
        frames.append(dict(lease,operation=dict(action_type="reproduce",args=dict(block_pos=[-5,64,-10]))))
    t.step(1,frames,code="INSUFFICIENT_RESOURCE")
    t.call("Observe")
    assert len(t.world["actors"])==2 and t.world["tick"]==0
    assert [a["skills"]["soul_balance"] for a in t.world["actors"]]==[10,9]
    t.call("Reset",dict(scene="gameplay",seed=11,actors=actors(10)))
    t.step(1,frames)
    children=[a for a in t.world["actors"] if a["species"]=="human_s"]
    assert len(children)==2 and len({a["actor_uuid"] for a in children})==2
    assert len({tuple(a["position"]) for a in children})==2
    assert len(t.world["transactions"])==2
    blocked=actors(10)
    for dx in (-1,0,1):
        for dz in (-1,0,1):
            if dx or dz:blocked.append(dict(key=f"block-{dx}-{dz}",species="witch_r",x=-4.5+dx,z=-9.5+dz))
    t.call("Reset",dict(scene="gameplay",seed=11,actors=blocked))
    t.step(1,[frames[0]],code="BLOCKED_POSITION")
    t.call("Observe")
    assert t.world["tick"]==0 and not t.world["transactions"]
    assert t.world["actors"][0]["skills"]["soul_balance"]==10
    pools={k:[dict(value=v,weight=1)] for k,v in dict(max_health=20,attack_damage=1,armor=31).items()}
    t.call("Reset",dict(config=dict(birth_attribute_pools=pools)),code="CONFIG_INVALID")
    print("ECONOMY_BATCH_POSITION_ROLLBACK_PASS")
finally:t.close()

from concurrent.futures import ThreadPoolExecutor
from mc_contracts.client import Client
from live_session import LiveWorld

t=LiveWorld("b","storage-native")
item=dict(item_id="minecraft:iron_sword",count=1,components={"minecraft:damage":7,
    "minecraft:enchantments":{"levels":{"minecraft:sharpness":2}}})
try:
    t.call("Reset",dict(scene="gameplay",seed=11,config=dict(initial_stock=[item]),actors=[
        dict(key="a",species="human_r",x=-3,z=-12),dict(key="b",species="human_r",x=3,z=-12)]))
    leases=[]
    for a in t.world["actors"]:
        r=t.call("AcquireActor",dict(actor_uuid=a["actor_uuid"],controller_id="storage"))
        lease=dict(actor_uuid=a["actor_uuid"],actor_session_id=r["actor_session_id"])
        t.leases.append(lease);leases.append(lease)
    def action(lease,operation):return dict(lease,operation=dict(action_type="storage",args=dict(
        operation=operation,human_r_uuid=lease["actor_uuid"],item=item)))
    frames=[action(a,"withdraw") for a in leases]
    t.step(1,frames,code="INSUFFICIENT_RESOURCE")
    assert t.call("GetStorage")["items"][0]["count"]==1
    def compete(frame):
        client=Client()
        try:return client.call(t.world,"Step",dict(expected_tick=0,n_ticks=10,actions=[frame]),t.env)
        finally:client.close()
    with ThreadPoolExecutor(2) as pool:results=list(pool.map(compete,frames))
    assert sum(r["code"]=="OK" for r in results)==1,results
    t.call("Observe")
    winner=next(a for a in t.world["actors"] if a["inventory"])
    stack=winner["inventory"][0]["stack"]
    assert stack["components"]["minecraft:damage"]==7
    assert stack["components"]["minecraft:enchantments"]["levels"]["minecraft:sharpness"]==2
    assert t.call("GetStorage")["items"]==[]
    lease=next(a for a in leases if a["actor_uuid"]==winner["actor_uuid"])
    t.step(1,[action(lease,"deposit")])
    assert t.call("GetStorage")["items"][0]==stack
    applied=t.call("SetConfig",dict(shared_storage_enabled=False))
    assert applied["applied_tick"]==t.world["tick"]
    t.step(1,[action(lease,"withdraw")],code="FEATURE_DISABLED")
    assert t.call("GetStorage")["items"][0]==stack
    t.call("Reset")
    assert t.call("GetStorage")["enabled"] is True
    assert len(t.world["actors"])==2 and t.world["tick"]==0
    assert t.call("GetStorage")["items"][0]==stack
    print("STORAGE_COMPETITION_COMPONENTS_SWITCH_RESET_PASS",[r["code"] for r in results])
finally:t.close()

from uuid import uuid4
from live_session import LiveWorld
from spawn_fixture import region

t=LiveWorld("b","spawn-effects")
regions=[region("left",-16,0),region("right",0,16)]
try:
    cfg=dict(spawn_regions=regions,global_spawn_rate=dict(zombie_r=60))
    t.call("Reset",dict(scene="gameplay",config=cfg,actors=[dict(key="w",species="witch_r",x=.5,z=-12.5)]))
    key=str(uuid4());effect=dict(region_id="left",multiplier=2,duration_ticks=20)
    for _ in range(3):t.call("AddSpawnEffect",effect,request_id=key)
    t.call("AddSpawnEffect",dict(region_id="left",multiplier=3,duration_ticks=10))
    def multiplier(name):return next(r for r in t.world["spawn"]["regions"] if r["region_id"]==name)["item_multiplier"]
    assert len(t.world["spawn"]["effects"])==2 and multiplier("left")==3 and multiplier("right")==1
    t.step(10);assert multiplier("left")==2
    t.step(10);assert multiplier("left")==1
    item=dict(item_id="mc:spawn_regulator",count=1,components={"minecraft:custom_data":{"spawn_multiplier":3,"duration_ticks":20}})
    t.call("Reset",dict(scene="gameplay",config=dict(spawn_regions=regions,initial_stock=[item]),actors=[dict(key="r",species="human_r",x=-3.5,z=-12.5)]))
    f=t.acquire("human_r")
    t.step(1,[dict(f,operation=dict(action_type="storage",args=dict(operation="withdraw",human_r_uuid=f["actor_uuid"],item=item)))])
    t.step(1,[dict(f,operation=dict(action_type="player_interact",args=dict(operation_id="use_item")))])
    assert multiplier("left")==3 and multiplier("right")==1 and not t.actor("human_r")["inventory"]
    t.step(20);assert multiplier("left")==1 and not t.world["spawn"]["effects"]
    t.call("Reset");assert not t.world["spawn"]["effects"]
    print("SPAWN_EFFECT_MAX_EXPIRY_ITEM_RETRY_RESET_PASS")
finally:t.close()

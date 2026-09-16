import math
from live_session import LiveWorld

t=LiveWorld("a","metrics-native")
try:
    t.call("Reset",dict(scene="gameplay",seed=11,actors=[
        dict(key="w0",species="witch_r",x=.1,z=.1),
        dict(key="w1",species="witch_r",x=.7,z=.7),
        dict(key="w2",species="witch_r",x=3.1,z=4.1)]))
    a,b,c=t.world["actors"]
    snapshot=t.world["snapshot_id"]
    args=dict(snapshot_id=snapshot,actor_a_uuid=a["actor_uuid"],actor_b_uuid=c["actor_uuid"])
    result=t.call("DistanceBetween",args)
    assert math.isclose(result["distance"],5,abs_tol=1e-9) and result["snapshot_id"]==snapshot
    region=dict(dimension_id="minecraft:overworld",xmin=0,ymin=64,zmin=0,xmax=10,ymax=96,zmax=10)
    result=t.call("GetOccupancy",dict(snapshot_id=snapshot,region=region))
    w=result["species"]["witch_r"]
    assert w["current_count"]==2 and w["current_score"]==.02 and w["new_cells"]==0,w
    t.call("DistanceBetween",dict(args,dimension_id="minecraft:the_nether"),code="DIMENSION_MISMATCH")
    frame=t.acquire()
    t.call("SetConfig",dict(mode="SPRINT"))
    t.step(15,[dict(frame,move=dict(world_dx=-1,world_dz=0))])
    old=t.call("DistanceBetween",args)
    assert old["distance"]==result.get("distance",5) and old["tick"]==0
    latest=t.call("GetOccupancy",{})["species"]["witch_r"]
    assert latest["visited_count"]>2 and latest["new_cells"]>0,latest
    t.call("Reset",dict(scene="gameplay",seed=11,actors=[
        dict(key="p3",species="witch_r",x=.5,z=3.5),
        dict(key="p5",species="witch_r",x=3.5,z=4.5),
        dict(key="p7",species="witch_r",x=7.5,z=.5),
        dict(key="dead",species="zombie_r",x=-5,z=5,dead=True)]))
    query=dict(snapshot_id=t.world["snapshot_id"],species="witch_r",point=[.5,64,.5])
    result=t.call("NearestSpeciesToPoint",query)
    assert result["distance"]==3
    empty=t.call("NearestSpeciesToPoint",dict(query,species="human_r"),code="EMPTY_SET")
    assert empty["distance"] is None
    dead=t.actor("zombie_r")
    result=t.call("DistanceBetween",dict(snapshot_id=t.world["snapshot_id"],
        actor_a_uuid=dead["actor_uuid"],actor_b_uuid=t.actor()["actor_uuid"]),code="ACTOR_DEAD")
    assert result["distance"] is None
    print("DISTANCE_OCCUPANCY_SNAPSHOT_PASS")
finally:
    t.leases.clear()
    t.close()

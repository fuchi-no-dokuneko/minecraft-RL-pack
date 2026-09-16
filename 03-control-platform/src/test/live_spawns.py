from live_session import LiveWorld

t=LiveWorld("b","spawn-native")
def region(name="score",xmin=-16,xmax=16,multiplier=1,cap=10,priority=0):
    return dict(region_id=name,priority=priority,region=dict(dimension_id="minecraft:overworld",xmin=xmin,ymin=64,zmin=-16,xmax=xmax,ymax=96,zmax=16),multipliers=dict(zombie_r=multiplier),cap=dict(zombie_r=cap))
try:
    for population,remaining in [(10,0),(12,0),(9,1)]:
        actors=[dict(key="w",species="witch_r",x=.5,z=-10.5)]+[
            dict(key=f"z{i}",species="zombie_r",x=-12+i*2,z=-14.5) for i in range(population)]
        t.call("Reset",dict(scene="gameplay",actors=actors))
        stats=t.call("GetSpawnConfig")["spawn"]["regions"][0]["species"]["zombie_r"]
        assert stats["world_alive"]==population and stats["remaining"]==remaining,stats
        assert sum(a["species"]=="zombie_r" for a in t.world["actors"])==population
    cfg=dict(global_spawn_rate=dict(zombie_r=60),world_cap=dict(zombie_r=1000),spawn_regions=[region(multiplier=2,cap=1000)],day_minutes=1/1200,night_minutes=[1])
    t.call("Reset",dict(scene="gameplay",config=cfg,actors=[dict(key="w",species="witch_r",x=.5,z=-12.5)]))
    t.call("SetConfig",dict(mode="SPRINT"));t.step(1200)
    ledger=t.call("GetSpawnConfig")["spawn"]["ledger"]["NATURAL:score:zombie_r"]
    assert ledger["attempts"]==120 and ledger["successes"]>0,ledger
    assert ledger["successes"]+ledger["rejections"]==120
    t.call("SetSpawnConfig",dict(expected_tick=t.world["tick"]+1,config=dict(global_spawn_rate=dict(zombie_r=0))),code="TICK_CONFLICT")
    t.call("SetSpawnConfig",dict(config=dict(global_spawn_rate=dict(zombie_r=-1))),code="CONFIG_INVALID")
    t.call("SetSpawnConfig",dict(config=dict(enabled_species=["witch_r"])))
    before=len(t.world["actors"]);t.step(10)
    assert len(t.world["actors"])==before
    print("SPAWN_CAP_RATE_NATIVE_PREDICATE_DISABLE_PASS",ledger)
finally:t.close()

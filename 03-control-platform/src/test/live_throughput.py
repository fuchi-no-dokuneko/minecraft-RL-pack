import json
import time
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld("b","structured-throughput")
try:
    t.call("Reset",dict(scene="castle_smoke",seed=11))
    t.call("SetConfig",{"mode":"SPRINT"})
    frame=t.acquire()
    # Keep evidence writes outside the timed RPC loop.
    times=[]
    simulation=[]
    for _ in range(150):
        started=time.perf_counter()
        result=t.client.call(t.world,"Step",dict(expected_tick=t.world["tick"],n_ticks=10,actions=[frame]),t.env)
        times.append(time.perf_counter()-started)
        simulation.append(result.get("simulation_ms"))
        assert result["code"]=="OK" and result["actual_ticks"]==10,result
        t.world.update(result["observation"])
    times.sort()
    report=dict(transitions=150,elapsed=sum(times),transitions_per_second=150/sum(times),
                p50=times[75],p95=times[142],simulation_ms=simulation,
                world_uuid=t.world["world_uuid"],incarnation=t.world["incarnation"])
    Path("fan-out/structured-throughput-summary.json").write_text(json.dumps(report,indent=2))
    print(report)
finally:t.close()

import math
import time
from live_session import LiveWorld

t=LiveWorld("b","tick-boundary-parity")
traces=[]
try:
    for mode in ("FROZEN","SPRINT"):
        t.call("Reset",dict(scene="gameplay",seed=11,actors=[
            dict(key="witch",species="witch_r",x=.5,z=-10.5),
            dict(key="human-r",species="human_r",x=-8.5,z=-10.5),
            dict(key="human-s",species="human_s",x=8.5,z=-10.5)]))
        t.call("SetConfig",dict(mode=mode))
        frame=t.acquire() if not t.leases else t.leases[0]
        before=t.world["actors"]
        time.sleep(5)
        t.call("Observe")
        assert t.world["tick"]==0 and before==t.world["actors"]
        samples=[]
        for count in (1,10,100):
            result=t.step(count,[frame])
            assert result["actual_ticks"]==count
            row=[]
            for a in t.world["actors"]:
                if a["species"].startswith("human_"):
                    assert a["simulation_updates"]==t.world["tick"]
                row.append({k:a[k] for k in ("species","position","velocity","health","skills")})
            samples.append(row)
        traces.append(samples)
    for left,right in zip(*traces,strict=True):
        for a,b in zip(left,right,strict=True):
            for field in ("position","velocity"):
                assert all(math.isclose(x,y,abs_tol=1e-6,rel_tol=0) for x,y in zip(a[field],b[field]))
            assert (a["species"],a["health"],a["skills"])==(b["species"],b["health"],b["skills"])
    print("FREEZE_STEP_1_10_100_PLAYER_PARITY_PASS")
finally:t.close()

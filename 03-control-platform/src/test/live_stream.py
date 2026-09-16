import json
import time
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld("b","stream-limit-regression")
try:
    t.call("Reset",dict(scene="castle_smoke",seed=11))
    size=count=0
    started=time.monotonic()
    while size<32*1024*1024:
        r=t.client.call(t.world,"Observe")
        assert r["code"]=="OK",r
        observation=r["observation"]
        assert observation["episode_id"]==t.world["episode_id"] and observation["tick"]==0
        size+=len(json.dumps(observation,separators=(",",":")).encode())
        count+=1
    report=dict(observations=count,observation_bytes=size,elapsed=time.monotonic()-started,
                world_uuid=t.world["world_uuid"],incarnation=t.world["incarnation"])
    Path("fan-out/stream-limit-result.json").write_text(json.dumps(report,indent=2))
    print("WORLDLINK_OVER_32_MIB_PASS",report)
finally:t.close()

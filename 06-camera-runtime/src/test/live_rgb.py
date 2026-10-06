import base64
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from live_session import LiveWorld
from observer_readiness import ready

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a',"live-rgb")
camera=sys.argv[2] if len(sys.argv)>2 else 'train'
results=[]
try:
    t.call("Reset",dict(scene="gameplay",actors=[dict(key="witch_r",species="witch_r",x=.5,z=-10.5)]))
    t.call("SetConfig",{"mode":"SPRINT"})
    actor=t.acquire()
    ready(t,actor['actor_uuid'],[camera])
    for mode in ["tracking","third_person","first_person","top_down","fixed","free"]:
        observation=dict(rgb=True,camera_id=camera,mode=mode,actor_uuid=actor["actor_uuid"],resource_pack_id="vanilla")
        if mode in {"fixed","free"}:
            observation["pose"]=dict(x=.5 if mode=="fixed" else 3,y=65.2,z=-15.5,yaw=0 if mode=="fixed" else 25,pitch=0,fov=40)
        result=t.call("Step",dict(expected_tick=t.world["tick"],n_ticks=1,actions=[actor],observation=observation))
        frame=result["frame"]
        pixels=np.frombuffer(base64.b64decode(frame["rgb"]),dtype=np.uint8).reshape(256,256,3)
        assert pixels.std()>5
        if mode=="first_person":
            # The open northern view has blue sky; a rendered witch face does not.
            assert pixels[:70,:,2].mean()>pixels[:70,:,0].mean()+15
        assert frame["tick"]==result["tick_end"]==t.world["tick"]
        assert frame["snapshot_id"]==result["observation"]["snapshot_id"]
        assert frame["captured_ns"]>frame["resource_ready_ns"]
        Image.fromarray(pixels).save(f"fan-out/rgb-{mode}.png")
        results.append(dict(mode=mode,tick=frame["tick"],frame_id=frame["frame_id"],pose=frame["camera_pose"],
                            shape=list(pixels.shape),std=float(pixels.std()),capture_duration_ns=frame["capture_duration_ns"]))
    tick=t.world["tick"]
    result=t.call("Observe",dict(observation=observation))
    assert result["frame"]["tick"]==tick==t.world["tick"]
    print("NATIVE_RGB_SIX_POSES_AND_FROZEN_OBSERVE_PASS")
finally:
    Path("fan-out/rgb-summary.json").write_text(json.dumps(results,indent=2))
    t.close()

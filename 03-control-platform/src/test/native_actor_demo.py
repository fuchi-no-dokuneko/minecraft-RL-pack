import json,sys
from pathlib import Path
from live_session import LiveWorld

root=Path(__file__).resolve().parents[3]
spec=json.loads((root/"02-minecraft-runtime/config/content-config/native-demo.json").read_text())
t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else "a","native-input-demo")
try:
    t.call("Reset",dict(scene="gameplay",actors=spec["actors"],config=dict(day_minutes=600)))
    f=t.acquire("human_r")
    t.step(1,[dict(f,operation=dict(action_type="set_patrol",args=dict(
        human_s_uuid=t.actor("human_s")["actor_uuid"],waypoints=spec["waypoints"],
        dwell_ticks=spec["dwell_ticks"],loop=True)))])
    (root/"06-camera-runtime/data/uat/camera.json").write_text(json.dumps(spec["camera"]))
    t.call("SetCamera",dict(camera_id="uat",mode="fixed",pose=spec["camera"],actor_uuid=t.actor("human_s")["actor_uuid"]))
    t.acquire("witch_r")
finally:
    t.heartbeat.close()
    for lease in t.leases:t.call("ReleaseActor",dict(lease,next_mode="EXTERNAL_WAIT"))
    t.call("ReleaseEnvironment",dict(mode="PLAY"))
    t.client.close()
print("NATIVE_ACTOR_DEMO_PLAYING")

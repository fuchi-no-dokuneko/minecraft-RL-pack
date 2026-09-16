import base64
import json
import threading
import time
import httpx
from PIL import Image


def relay(folder, stop, url):
    delivered=folder/"delivered"
    delivered.mkdir(parents=True,exist_ok=True)
    with httpx.Client(verify=False,trust_env=False,timeout=5) as client:
        while not stop.wait(.05):
            for path in folder.glob("*.json"):
                try:
                    meta=json.loads(path.read_text())
                    png=path.with_suffix(".png")
                    started=time.perf_counter_ns()
                    frame=meta
                    if meta.get('code')!='OBSERVATION_UNAVAILABLE':
                        with Image.open(png) as image:
                            if image.size != (256,256):raise ValueError("invalid framebuffer dimensions")
                            rgb=image.convert("RGB").tobytes()
                        frame=dict(meta,shape=[256,256,3],dtype="uint8",encoding="base64-rgb",
                            rgb=base64.b64encode(rgb).decode(),decode_duration_ns=time.perf_counter_ns()-started)
                    result=client.post(url+"/api/frames",json=frame)
                    if result.status_code==409 and result.json().get("code")=="OBSERVATION_UNAVAILABLE":
                        rejected=folder/"rejected"
                        rejected.mkdir(exist_ok=True)
                        if png.exists():png.replace(rejected/png.name)
                        path.replace(rejected/path.name)
                        print(f"FRAME_REJECTED {meta['frame_id']}",flush=True)
                        continue
                    result.raise_for_status()
                    if result.json()["code"] != "OK":
                        raise ValueError(result.text)
                    if png.exists():png.replace(delivered/png.name)
                    path.replace(delivered/path.name)
                except (OSError,ValueError,httpx.HTTPError) as error:
                    print(f"FRAME_RELAY_RETRY {path.name}: {error}",flush=True)
                    stop.wait(.5)


def start(folder,url):
    stop=threading.Event()
    thread=threading.Thread(target=relay,args=(folder,stop,url),daemon=True)
    thread.start()
    return stop,thread

import threading
import time
import httpx
from .client import Client


class Heartbeat:
    def __init__(self, world, env_session_id, actors, url="https://127.0.0.1:8443"):
        self.world, self.env, self.actors, self.url = world, env_session_id, actors, url
        self.stop_event = threading.Event()
        self.error = None
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def run(self):
        client = Client(self.url)
        last_success=time.monotonic()
        try:
            while not self.stop_event.wait(1):
                try:
                    result = client.call(self.world, "Heartbeat", {"actors": list(self.actors)}, self.env)
                except httpx.HTTPError as error:result=dict(code='WORLD_UNAVAILABLE',reason=str(error))
                if result['code'] in {'STALE_EPISODE','BUSY','WORLD_UNAVAILABLE'}:
                    self.error=result
                    if time.monotonic()-last_success>=5:return
                    continue
                if result["code"] != "OK":
                    self.error = result
                    return
                last_success=time.monotonic();self.error=None
        except Exception as error:
            self.error = str(error)
        finally:
            client.close()

    def close(self):
        self.stop_event.set()
        self.thread.join(13)

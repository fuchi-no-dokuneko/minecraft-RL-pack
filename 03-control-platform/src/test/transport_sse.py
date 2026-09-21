import json,threading,time
import httpx


class EventProbe:
    def __init__(self):
        self.events=[];self.error=None;self.done=threading.Event();self.ready=threading.Event()
        self.thread=threading.Thread(target=self.read,daemon=True);self.thread.start()
        assert self.ready.wait(10),'SSE_START_TIMEOUT'
        assert self.error is None,self.error

    def read(self):
        try:
            with httpx.Client(verify=False,trust_env=False,timeout=10) as client:
                with client.stream('GET','https://127.0.0.1:8443/api/events?cursor=0') as response:
                    response.raise_for_status();assert response.headers['content-type'].startswith('text/event-stream')
                    self.ready.set()
                    for line in response.iter_lines():
                        if self.done.is_set():break
                        if line.startswith('data: '):self.events.append(json.loads(line[6:]))
        except Exception as error:self.error=repr(error);self.ready.set()

    def matching(self,requests):
        deadline=time.monotonic()+10
        while time.monotonic()<deadline:
            rows=[v for v in self.events if v.get('event_type')=='ACTOR_ACTION'
                and v['payload']['payload']['request_id'] in requests]
            if len(rows)==len(requests):return rows
            assert self.error is None,self.error;time.sleep(.05)
        raise AssertionError(('SSE_ACTIONS_MISSING',len(rows),len(requests),self.error))

    def close(self):
        self.done.set();self.thread.join(2);assert not self.thread.is_alive()

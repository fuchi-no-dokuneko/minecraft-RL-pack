import json
from queue import Queue,Empty,Full
from threading import Event,Thread
import httpx


class MetricPublisher:
    def __init__(self,directory,url=None):
        if url is None:
            from mc_contracts.endpoint import control
            url=control()['url']
        self.path=directory/'metric-delivery.jsonl';self.url=url
        self.queue=Queue(maxsize=1);self.stopped=Event()
        self.thread=Thread(target=self.run,name='training-metrics',daemon=True)
        self.thread.start()

    def submit(self,value):
        try:self.queue.put_nowait(value)
        except Full:
            try:self.queue.get_nowait()
            except Empty:pass
            self.queue.put_nowait(value)

    def run(self):
        with httpx.Client(base_url=self.url,verify=False,timeout=2,trust_env=False) as client:
            while not self.stopped.is_set() or not self.queue.empty():
                try:sample=self.queue.get(timeout=.2)
                except Empty:continue
                row=dict(sequence=sample['sequence'])
                try:
                    response=client.post('/api/training/metrics',json=sample)
                    response.raise_for_status();row['result']=response.json()
                except (httpx.HTTPError,ValueError) as error:row['error']=str(error)
                with self.path.open('a') as stream:stream.write(json.dumps(row)+'\n')

    def close(self):
        self.stopped.set();self.thread.join(timeout=5)

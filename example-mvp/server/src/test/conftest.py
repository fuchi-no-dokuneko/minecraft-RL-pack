import os
import gzip
import json
import time
from pathlib import Path
import pytest
import grpc
from lab.rpc import Client
from lab.paths import ROOT

@pytest.fixture
def live(request):
    instance=os.environ.get('RL_TEST_INSTANCE','a');c=Client(instance);records=[]
    grpc.channel_ready_future(c.channel).result(timeout=120)
    class Session:
        instance=os.environ.get("RL_TEST_INSTANCE","a")
        def call(self,method,**args):
            result=c.call(method,**args)
            records.append({'method':method,'args':args,'reply':result})
            return result
        def observe(self):return self.call('Observe')
        def step(self,n):
            s=self.observe();return self.call('Step',ticks=n,expected_tick=s['tick'])
        def control(self,actor='human',owner='RL'):
            r=self.call('AcquireControl',actor_id=actor,controller=owner)
            assert r['ok'],r
            return r['data']['lease']
    session=Session()
    r=session.call('InitScenario',data={'seed':712367});assert r['ok'],r
    yield session
    directory=ROOT/'evidence/integration';directory.mkdir(exist_ok=True)
    name=f'{time.time_ns()}-{request.node.name}.json.gz'
    with gzip.open(directory/name,'wt') as stream:json.dump(records,stream)
    c.close()

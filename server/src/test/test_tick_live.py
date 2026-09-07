import time
import pytest

@pytest.mark.parametrize('n',[1,10,100])
def test_exact_step(live,n):
    before=live.observe()['tick'];r=live.step(n)
    assert r['ok'],r
    assert r['tick']-before==n

def test_frozen_world(live):
    before=live.observe()
    time.sleep(.25)
    after=live.observe()
    assert before['tick']==after['tick']
    assert before['data']['actors']==after['data']['actors']

def test_sprint_throughput(live):
    live.call('SetMode',data={'mode':'SPRINT'})
    start=time.perf_counter();r=live.step(100);elapsed=time.perf_counter()-start
    assert r['ok'],r
    assert 100/elapsed>20
    live.call('SetMode',data={'mode':'FROZEN'})

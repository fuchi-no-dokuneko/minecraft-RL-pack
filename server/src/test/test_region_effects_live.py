from collections import Counter
from test_control_live import submit

def attempts(live):
    return Counter(e['details']['region'] for e in live.observe()['data']['events'] if e['type']=='spawn_attempt')

def setup(live):
    live.call('InitScenario',data={'seed':712367})
    live.call('SetSpawnConfig',expected_tick=live.observe()['tick'],data={'scope':'global','frequency':10,'cap':100})

def test_item_multiplier_and_outside_region(live):
    setup(live);live.step(20);baseline=attempts(live)
    assert baseline=={'west':2,'east':2}
    setup(live);lease=live.control()
    assert submit(live,lease,kind='ability',ability='region')['ok']
    live.step(20);actual=attempts(live)
    assert actual=={'west':4,'east':2}

def test_overlapping_effects_expiry_and_reset(live):
    lease=live.control()
    assert submit(live,lease,kind='ability',ability='region')['ok'];live.step(20)
    live.call('Fixture',data={'op':'regulator','multiplier':3,'duration_ticks':60})
    assert submit(live,lease,2,kind='ability',ability='region')['ok'];live.step(1)
    effects=live.call('GetSpawnConfig')['data']['effects']
    assert sorted(e['multiplier'] for e in effects)==[2,3]
    live.step(20)
    assert [e['multiplier'] for e in live.call('GetSpawnConfig')['data']['effects']]==[3]
    live.step(40)
    assert live.call('GetSpawnConfig')['data']['effects']==[]
    live.call('InitScenario',data={'seed':712367})
    assert live.call('GetSpawnConfig')['data']['effects']==[]

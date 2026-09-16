import json
from lab.paths import ROOT

def test_variant_damage_and_config_reload(live):
    for actor,health in [('monster',20),('advanced',40)]:
        before=live.call('Observe',actor_id=actor)['data']
        assert before['max_health']==health
        result=live.call('Fixture',data={'op':'damage','actor_id':actor,'amount':12})
        assert result['ok'] and result['data']['health']==health-12
    base=live.call('Fixture',data={'op':'damage','actor_id':'monster','amount':12})
    enhanced=live.call('Fixture',data={'op':'damage','actor_id':'advanced','amount':12})
    assert not base['data']['alive'] and enhanced['data']['health']==16
    third=live.call('Fixture',data={'op':'damage','actor_id':'advanced','amount':12})
    assert third['data']['alive'] and third['data']['health']==4
    assert not live.call('Fixture',data={'op':'damage','actor_id':'advanced','amount':12})['data']['alive']
    config=ROOT/'server/config/content-config/species.json';original=config.read_bytes()
    try:
        value=json.loads(original);value['sentinel']['enhanced']['health']=48
        config.write_text(json.dumps(value))
        live.call('InitScenario',data={'seed':712367})
        assert live.call('Observe',actor_id='advanced')['data']['max_health']==48
    finally:
        config.write_bytes(original)
        live.call('InitScenario',data={'seed':712367})

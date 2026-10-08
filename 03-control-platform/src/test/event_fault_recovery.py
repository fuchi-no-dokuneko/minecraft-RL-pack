import json


def verify(p,client,kind,results):
    mutated=json.loads((p.run/'event-failure-mutated.json').read_text())
    if kind=='CONFIG_APPLIED':assert not mutated['effective_config']['hunger_enabled']
    else:
        witch=next(a for a in mutated['actors'] if a['species']=='witch_r')
        assert witch['skills']['potions']['COMMAND']==0
    results['mutated']=mutated
    (p.run/'domain-events.jsonl').rmdir();p.close()
    (p.run/'event_failure-ready.json').unlink()
    p.start('resume');state=p.wait('event_failure-ready.json')
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    assert world['load_kind']=='UNCLEAN_RESET' and world['tick']==0
    assert world['effective_config']['hunger_enabled']
    assert next(a for a in world['actors'] if a['species']=='witch_r')['skills']['potions']['COMMAND']==1
    results['recovered']=world

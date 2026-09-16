def test_turret_faction_range_ammo(live):
    live.call('Fixture',data={'op':'actor','actor_id':'advanced','x':20,'z':20})
    live.call('Fixture',data={'op':'actor','actor_id':'monster','x':3,'z':4})
    live.call('Fixture',data={'op':'turret','ammo':2})
    live.step(21)
    state=live.observe()['data'];hits=[e for e in state['events'] if e['type']=='turret_hit']
    assert len(hits)==2
    shots=[e for e in state['events'] if e['type']=='turret_shot']
    assert len(shots)==2 and [e['tick'] for e in shots]==[e['tick'] for e in hits]
    assert all(e['details']['target']=='monster' for e in hits)
    actors={a['actor_id']:a for a in state['actors']}
    assert actors['advanced']['health']==40
    assert actors['human']['health']==20

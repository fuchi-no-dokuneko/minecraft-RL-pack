def validate(record):
    state=record['result'];scene=state['facts'];life=state['life']
    assert len(scene['rows'])==61 and scene['rows'][-1]['tick']==600
    ledger=scene['rows'][-1]['spawn']['ledger']['NATURAL:observer:zombie_r']
    assert ledger['attempts']==30 and ledger['successes']>0
    kinds={e['event_type'] for e in scene['events']}
    assert {'PHASE_CHANGED','POTION_REFILL','REVIVED','POTION_THROW','POTION_HIT'}<=kinds
    assert life['sleep']['states'][1]['sleep_ticks']==99
    assert not life['sleep']['states'][2]['sleeping']
    assert life['removal']['corpse_present_at_death'] and life['removal']['corpse_removed']
    assert [a['dimension_id'] for a in life['portal']['rows']]==['minecraft:the_nether','minecraft:overworld']
    return dict(observer_count=record['observer_count'],spawn=ledger,events=len(scene['events']),
        sleep_tick=life['sleep']['tick'],removal_ticks=[r['tick'] for r in life['removal']['rows']])

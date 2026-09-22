import json
from pathlib import Path
from live_session import LiveWorld

worlds=[];out={}
try:
    worlds=[LiveWorld(name,'potion-feature-'+name) for name in ('a','b')];a,b=worlds
    for t in worlds:t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=-12,z=-12)],
        config=dict(initial_potions=1,training_potions_enabled=True)))
    frame=a.acquire();a.call('Observe');before=a.world.copy()
    out['before']=[t.call('GetCapabilities') for t in worlds]
    changed=a.call('SetFeature',dict(feature_id='training_potions',enabled=False))
    assert changed['applied_tick']==before['tick']
    disabled=a.call('GetCapabilities');out['disabled']=disabled
    assert not disabled['features']['training_potions']
    assert 'actor.cast_potion' not in {v['capability_id'] for v in disabled['capabilities']}
    other=b.call('GetCapabilities')
    # Request identity, transport timings and platform cursor vary per query.
    facts=lambda r:{k:v for k,v in r.items() if k not in ('request_id','timings','event_cursor')}
    assert facts(other)==facts(out['before'][1])
    action=dict(frame,operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',
        launch_direction=dict(x=0,y=-1,z=0))))
    a.step(1,[action],code='FEATURE_DISABLED');a.call('Observe')
    assert a.world['tick']==before['tick'] and a.actor()==before['actors'][0]
    a.call('SetFeature',dict(feature_id='training_potions',enabled=True))
    enabled=a.call('GetCapabilities');out['enabled']=enabled
    assert 'actor.cast_potion' in {v['capability_id'] for v in enabled['capabilities']}
    a.step(10,[action]);assert a.actor()['skills']['potions']['SUMMON']==0
    events=a.call('GetEvents',dict(after=0))['events'];out['events']=events
    assert len([e for e in events if e['event_type']=='POTION_THROW'])==1
    assert len(a.world['actors'])==4
    out['status']='PASS';print('NATIVE_TRAINING_POTION_ACTIVATION_ISOLATION_CAST_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    for t in worlds:t.close()
    Path('fan-out/potion-feature-result.json').write_text(json.dumps(out,indent=2))

import json
from pathlib import Path
from mc_contracts.catalog import catalog
from mc_contracts.settings import settings_schema
from live_session import LiveWorld

worlds=[];out={}


def check(t,full,storage):
    actual=t.call('GetCapabilities')
    assert actual['composition']==('full' if full else 'control'),'Fixture requires control A and full B'
    expected=[v for v in catalog() if (full or not v.get('requires_camera'))
        and (storage or v.get('enabled_by')!='shared_storage_enabled')]
    assert actual['capabilities']==expected
    assert len(actual['modules'])==(10 if full else 8)
    t.call('Observe')
    assert t.world['capabilities']==[v['capability_id'] for v in expected]
    assert actual['effective_settings']==t.world['effective_config']
    assert actual['configuration_schema']==settings_schema()
    assert set(actual['configuration_schema']['properties'])==set(actual['effective_settings'])
    assert actual['features']['shared_storage']==storage
    return actual


try:
    worlds=[LiveWorld(name,'capability-matrix-'+name) for name in ('a','b')];a,b=worlds
    for t in worlds:
        t.call('Reset',dict(scene='gameplay',config=dict(shared_storage_enabled=True,
            initial_stock=[dict(item_id='minecraft:iron_sword',count=1)])))
    out['before']=[check(a,False,True),check(b,True,True)]
    a.call('SetCamera',dict(camera_id='uat',mode='top_down',actor_uuid=a.actor()['actor_uuid']),code='FEATURE_DISABLED')
    frame=a.acquire('human_r');a.call('Observe');tick=a.world['tick']
    stock=b.call('GetStorage');b_tick=b.world['tick']
    off=a.call('SetFeature',dict(feature_id='shared_storage',enabled=False))
    assert off['applied_tick']==tick
    out['disabled']=[check(a,False,False),check(b,True,True)]
    item=dict(item_id='minecraft:iron_sword',count=1)
    action=dict(frame,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=frame['actor_uuid'],item=item)))
    before=a.actor('human_r');a.step(1,[action],code='FEATURE_DISABLED');a.call('Observe')
    assert a.world['tick']==tick and a.actor('human_r')==before
    assert a.call('GetStorage')['total_items']==1
    a.call('SetFeature',dict(feature_id='shared_storage',enabled=True));out['restored']=check(a,False,True)
    a.step(1,[action]);assert a.call('GetStorage')['total_items']==0
    assert a.actor('human_r')['inventory'][0]['stack']['item_id']==item['item_id']
    assert b.call('GetStorage')['total_items']==stock['total_items']==1
    b.call('Observe');assert b.world['tick']==b_tick
    out['status']='PASS';print('NATIVE_EIGHT_TEN_MODULE_CAPABILITY_SCHEMAS_STORAGE_ACTIVATION_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    for t in worlds:t.close()
    Path('fan-out/capability-matrix-result.json').write_text(json.dumps(out,indent=2))

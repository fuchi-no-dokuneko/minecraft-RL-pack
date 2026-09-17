import json
from pathlib import Path
from storage_probe import StorageProbe

p=StorageProbe();result={}
try:
    p.keys.focus();p.menu(0);state=p.wait(lambda s:s.get('lease') is not None)
    env=state['env_session_id'];old=state['lease'];initial=p.control_call('GetStorage')['items']
    before=p.count('minecraft:oak_planks');p.keys.tap('g');p.view()
    p.slot(p.find('minecraft:oak_planks'));p.keys.tap('g');p.view(lambda v:not v['open'])
    p.step();assert p.count('minecraft:oak_planks')==before
    assert p.control_call('GetStorage')['items']==initial;result['closed_queue']='discarded'
    p.keys.tap('g');p.view();p.slot(p.find('minecraft:oak_planks'))
    moved=p.control_call('TransferActor',dict(old,next_controller_id='after-native-storage'))
    p.wait(lambda s:not s.get('lease'));p.view(lambda v:not v['open'])
    state=p.read();fresh=dict(old,actor_session_id=moved['actor_session_id'])
    args=dict(expected_tick=state['tick'],n_ticks=1,actions=[old])
    rejected=p.client.call(state,'Step',args,env);assert rejected['code']=='CONTROL_CONFLICT'
    args['actions']=[fresh];accepted=p.client.call(state,'Step',args,env);assert accepted['code']=='OK'
    assert p.client.call(state,'GetStorage')['items']==initial
    for method,args in [('ReleaseActor',dict(fresh,next_mode='EXTERNAL_WAIT')),('ReleaseEnvironment',dict(mode='FROZEN'))]:
        assert p.client.call(state,method,args,env)['code']=='OK'
    result.update(old_rejected=rejected,accepted=accepted)
    print('NATIVE_STORAGE_CLOSE_HANDOFF_PENDING_CANCEL_PASS')
finally:
    Path('fan-out/native-storage-handoff.json').write_text(json.dumps(result,indent=2));p.close('native-storage-handoff')

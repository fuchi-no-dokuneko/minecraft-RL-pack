def exercise(p,result):
    p.button(1);view=p.view(lambda v:v['ready'] and v['page'].get('cursor')==45)
    slot=p.find('minecraft:iron_sword');item=next(s['stack'] for s in view['slots'] if s['slot']==slot)
    p.slot(slot)
    state=p.read();peer=next(a for a in state['actors'] if a['actor_uuid']!=state['lease']['actor_uuid'])
    lease=p.control_call('AcquireActor',dict(actor_uuid=peer['actor_uuid'],controller_id='storage-peer'))
    frame=dict(actor_uuid=peer['actor_uuid'],actor_session_id=lease['actor_session_id'])
    try:
        op=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=peer['actor_uuid'],item=item))
        won=p.control_call('Step',dict(expected_tick=state['tick'],n_ticks=1,actions=[dict(frame,operation=op)]))
        p.wait(lambda s:s['tick']==won['tick_end']);lost=p.apply('INSUFFICIENT_RESOURCE')
        assert p.count('minecraft:iron_sword')==0
        holder=next(a for a in lost['actors'] if a['actor_uuid']==peer['actor_uuid'])
        assert sum(i['stack']['count'] for i in holder['inventory'] if i['stack']['item_id']=='minecraft:iron_sword')==1
        result['competition']=dict(winner=won,loser=lost['receipt'])
    finally:p.control_call('ReleaseActor',dict(frame,next_mode='EXTERNAL_WAIT'))
    slot=p.find('minecraft:oak_planks');p.slot(slot)
    before=p.control_call('GetStorage')['items']
    p.control_call('SetConfig',dict(shared_storage_enabled=False));rejected=p.apply('FEATURE_DISABLED')
    assert p.control_call('GetStorage')['items']==before and p.count('minecraft:oak_planks')==0
    result['disabled']=dict(receipt=rejected['receipt'],page=p.view()['page'])
    p.control_call('SetConfig',dict(shared_storage_enabled=True));p.button(2)
    p.view(lambda v:v['ready'] and v['page'].get('enabled') is True)

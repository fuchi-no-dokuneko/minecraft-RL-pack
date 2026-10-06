"""Native birth, transactions and real item state beside the debug panel."""
from demo_capture import Demo,operation

t=Demo('economy')
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='parent',species='human_r',x=-4.5,z=-12.5,souls=30,yaw=0,pitch=20.5),
        dict(key='buyer',species='human_r',x=5.5,z=-12.5,souls=40,yaw=0,pitch=20.5)],
        config=dict(pickup_species=[],day_minutes=600,initial_stock=[])))
    f=t.acquire('human_r');parent=f['actor_uuid']
    t.view((-10.5,71,-15.5),(-5.7,64,-10.5),actor=parent,fov=65)
    t.begin();t.mark('Human R: 30 souls before birth',3)
    t.step(1,[operation(f,'reproduce',block_pos=[-5,64,-10])])
    child=t.actor('human_s');assert t.actor('human_r')['skills']['soul_balance']==20
    t.mark('Birth: new Human S, cost ten souls',4)
    t.step(1,[operation(f,'trade_souls',recipient_actor_uuid=child['actor_uuid'],amount=1)])
    assert t.actor('human_s')['skills']['soul_balance']==1
    t.mark('Trade one soul; individual transaction achievement',3)
    buyer=next(a for a in t.world['actors'] if a['species']=='human_r' and a['actor_uuid']!=parent)
    lease=t.call('AcquireActor',dict(actor_uuid=buyer['actor_uuid'],controller_id='uat-demo'))
    g=dict(actor_uuid=buyer['actor_uuid'],actor_session_id=lease['actor_session_id']);t.leases.append(g)
    t.view((0,71,-15.5),(4.3,64,-10.5),actor=buyer['actor_uuid'],fov=65)
    t.mark('Buyer: 40 souls before equipment purchases',2)
    for amount in [15,25]:
        t.step(1,[operation(g,'purchase',block_pos=[5,64,-10],soul_amount=amount)])
        t.mark('Purchase '+str(amount)+' souls; actual held equipment',3)
    buyer=t.identities()[g['actor_uuid']];assert buyer['skills']['soul_balance']==0
    item=buyer['inventory'][0]['stack']
    for kind in ['deposit','withdraw']:
        t.step(1,[operation(g,'storage',operation=kind,human_r_uuid=g['actor_uuid'],item=item)])
        t.mark('Shared storage '+kind+' with exact item components',2)
    assert t.identities()[g['actor_uuid']]['inventory']==buyer['inventory']
finally:t.finish()

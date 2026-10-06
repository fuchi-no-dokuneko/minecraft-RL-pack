import json,time,sys
from live_session import LiveWorld
from debug_probe import DATA,config,wait,screenshot,save

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'a','uat20261006-debug-trace');result={}
try:
    template=dict(game_mode='survival',max_health=24,attack_damage=2,armor=2,food=16,saturation=6,
        inventory=[dict(slot=0,stack=dict(item_id='mc:tnt_cannon',count=1)),
                   dict(slot=40,stack=dict(item_id='minecraft:shield',count=1))])
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(day_minutes=600,human_template=template),actors=[
        dict(key='witch',species='witch_r',x=-3.5,z=-12.5,souls=7),
        dict(key='human',species='human_r',x=.5,z=-12.5,souls=40)]))
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=t.actor('human_r')['actor_uuid'],
        pose=dict(x=-.7,y=67,z=-15,yaw=0,pitch=35,fov=65)))
    config(actor_uuid=t.actor('human_r')['actor_uuid'])
    value=wait(t.world,actor=t.actor('human_r')['actor_uuid'])
    for text in ('SOUL STONES 40','Weapon mc:tnt_cannon','Offhand minecraft:shield','CUMULATIVE REWARD 0.0'):
        assert any(text in line for line in value['lines']),(text,value)
    result['human']=value;result['human_image']=screenshot('debug-human')
    view=json.loads((DATA/'view.json').read_text())
    assert view['equipment_applied'][t.actor('human_r')['actor_uuid']]==t.actor('human_r')['equipment']
    result['equipment_applied']=view['equipment_applied']
    config(actor_uuid=t.actor()['actor_uuid']);result['witch']=wait(t.world,actor=t.actor()['actor_uuid'])
    lease=t.acquire();step=t.step(10,[dict(lease,move=dict(world_dx=1,world_dz=0,jump=False,sprint=False,sneak=False))])
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=t.actor()['actor_uuid'],
        pose=dict(x=-4.2,y=67,z=-15,yaw=0,pitch=35,fov=65)))
    value=wait(t.world);feed=json.loads((DATA/'debug-state.json').read_text())
    assert feed['reward']['cumulative']==step['reward']
    result['reward']=dict(step_reward=step['reward'],debug=feed['reward'],panel=value)
    before=t.call('Observe')['observation'];config(enabled=False);wait(enabled=False,status=None)
    time.sleep(.5);after=t.call('Observe')['observation']
    for key in ('tick','actors','ground_souls','damage_ledger','visited_cells'):
        assert before[key]==after[key],key
    config();wait(t.world);result['reward_image']=screenshot('debug-reward')
    result.update(status='PASS',toggle_world_unchanged=True)
finally:
    save('native',result);t.close()

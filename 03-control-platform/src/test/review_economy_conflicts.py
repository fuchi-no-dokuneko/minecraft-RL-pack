"""A committed purchase must not charge a buyer killed earlier in the batch."""
from uuid import uuid4


def checks(t,reset,operation):
    template=dict(game_mode='survival',max_health=1,attack_damage=2,armor=0,
                  food=20,saturation=5,inventory=[])
    actors=[dict(key=k,species='human_r',x=x,z=-11.5,souls=20)
            for k,x in [('attacker',3.5),('buyer',4.5)]]
    frames=reset(t,actors,human_template=template)
    t.call('SetConfig',dict(mode='SPRINT'));t.step(100)
    buyer=frames[1]['actor_uuid'];before=next(a for a in t.world['actors'] if a['actor_uuid']==buyer)
    actions=[operation(frames[0],'attack',target_actor_uuid=buyer),
             operation(frames[1],'purchase',block_pos=[5,64,-10],soul_amount=10)]
    args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=actions)
    request=str(uuid4());result=t.call('Step',args,request_id=request)
    assert [a['code'] for a in result['action_results']]==['OK','ACTOR_DEAD'],result
    after=next(a for a in t.world['actors'] if a['actor_uuid']==buyer)
    assert after['life_state']=='DEAD',after
    assert after['skills']['soul_balance']==before['skills']['soul_balance']==20
    assert not any(e['event_type']=='PURCHASE' for e in t.world['transactions'])
    for _ in range(3):assert t.call('Step',args,request_id=request)==result
    t.step(1);assert t.world['tick']==102

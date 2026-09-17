def death(t,mode):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='victim',species='witch_r',x=.5,z=-12.5,souls=7),
        dict(key='caster',species='witch_r',x=-3.5,z=-12.5),
        dict(key='human',species='human_r',x=.5,z=-14.5)],config=dict(
            initial_potions=1,potion_cap=2,refill_minutes=1/60,pickup_species=[],drop_probability=0,
            species_attributes=dict(witch_r=dict(max_health=1)))))
    victim=t.acquire();human=t.acquire('human_r');caster=t.world['actors'][1]
    lease=t.call('AcquireActor',dict(actor_uuid=caster['actor_uuid'],controller_id='refill-uat'))
    f=dict(actor_uuid=caster['actor_uuid'],actor_session_id=lease['actor_session_id']);t.leases.append(f)
    t.call('SetConfig',dict(mode=mode));t.cast(victim,'REVIVE',(.8,-.6,0));t.step(24)
    before=t.actor();assert before['skills']['potions']==dict(COMMAND=2,REVIVE=1,SUMMON=2)
    t.step(1,[dict(human,operation=dict(action_type='attack',args=dict(target_actor_uuid=victim['actor_uuid'])))])
    dead=t.actor();assert dead['life_state']=='DEAD',dead
    t.step(74);assert t.actor()['skills']['potions']==before['skills']['potions']
    t.cast(f,'REVIVE',(.8,-.6,0),ticks=20);alive=t.actor()
    event=next(e for e in t.events() if e['event_type']=='REVIVED' and e['payload']['actor_uuid']==victim['actor_uuid'])
    assert alive['life_index']==2 and alive['entity_uuid']!=before['entity_uuid']
    assert alive['skills']['potions']==before['skills']['potions']
    due=event['tick']+20;assert alive['skills']['next_refill_tick']==due
    assert due>t.world['tick'];t.step(due-t.world['tick']-1)
    assert t.actor()['skills']['potions']==before['skills']['potions']
    t.step(1);assert set(t.actor()['skills']['potions'].values())=={2}
    assert t.actor()['skills']['soul_balance']==7
    refills=[e['tick'] for e in t.events() if e['event_type']=='POTION_REFILL' and e['payload']['actor_uuid']==victim['actor_uuid']]
    assert refills==[20,due],refills
    out=dict(mode=mode,episode_id=t.world['episode_id'],death=t.world['deaths'][0],revive=event,
        before=before,after=alive,refill_ticks=refills)
    t.release_actors();return out

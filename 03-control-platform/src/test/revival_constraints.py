from revival_clock_cases import setup,alive,revives,KINDS


def blocked(t):
    f=setup(t,blocker=True);h=t.acquire('human_r');t.advance(36)
    t.cast(f,'REVIVE',(.8,-.6,0),ticks=10)
    assert t.actor('skeleton_r')['life_state']=='DEAD'
    assert t.actor('zombie_r')['life_state']=='ALIVE'
    failures=[e for e in t.events() if e['event_type']=='SPAWN_ATTEMPT' and e['payload']['code']=='BLOCKED_POSITION']
    assert failures and t.world['deaths'][0]['status']=='DEAD'
    t.step(20,[dict(h,move=dict(world_dx=0,world_dz=-1))]);alive(t)
    event=next(e for e in revives(t) if e['payload']['actor_uuid']==t.actor('skeleton_r')['actor_uuid'])
    assert 46<event['tick']<=66 and t.actor('skeleton_r')['position'][1]==64
    result=dict(failures=failures,events=revives(t),deaths=t.world['deaths']);t.release_actors();return result


def disabled(t):
    f=setup(t);t.call('SetConfig',dict(enabled_species=['witch_r','skeleton_r','creeper_r']))
    t.advance(36);t.cast(f,'REVIVE',(.8,-.6,0),ticks=10)
    assert t.actor('skeleton_r')['life_state']=='ALIVE' and t.actor('zombie_r')['life_state']=='DEAD'
    hit=next(e for e in t.events() if e['event_type']=='POTION_HIT')
    assert any(r['code']=='SPECIES_DISABLED' for r in hit['payload']['result']),hit
    t.call('SetConfig',dict(enabled_species=['witch_r','creeper_r',*KINDS]));t.step(1);alive(t)
    assert next(e['tick'] for e in revives(t) if e['payload']['actor_uuid']==t.actor('zombie_r')['actor_uuid'])==47
    result=dict(hit=hit,events=revives(t),deaths=t.world['deaths']);t.release_actors();return result

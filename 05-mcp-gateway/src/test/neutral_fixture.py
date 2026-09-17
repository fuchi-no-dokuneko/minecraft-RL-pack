from gameplay_probe import GameplayProbe,cell


def prepare(lava):
    t=GameplayProbe('b','mcp-neutral-setup-'+str(lava))
    try:
        blocks=cell(0,-13)+[dict(x=0,y=64,z=-13,block='minecraft:lava')] if lava else [
            dict(x=x,y=y,z=z,block='minecraft:air')
            for x in range(-1,2) for z in range(-14,-11) for y in (62,63)]
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=.5,z=-12.5)],
            config=dict(scene_blocks=blocks,initial_potions=0,refill_minutes=1/12,
                day_minutes=600,pickup_species=[],species_attributes=dict(witch_r=dict(max_health=200)))))
        t.call('SetConfig',dict(mode='SPRINT'))
        return t.world.copy()
    finally:t.close()


def check(lava,rows,events):
    start,end=rows[0],rows[-1]
    assert end['tick']==100 and len(rows)==101
    for row in rows:
        actor=row['actors'][0]
        assert actor['controller']=='EXTERNAL_WAIT'
        assert not actor['self_ability']['drinking']
        assert actor['entity_age']==row['tick']
    actor=end['actors'][0]
    assert actor['skills']['potions']==dict(COMMAND=1,REVIVE=1,SUMMON=1)
    assert not any(e['event_type'] in ('POTION_THROW','SELF_ABILITY_STARTED') for e in events)
    if lava:
        damage=[e for e in events if e['event_type']=='DAMAGE']
        assert damage and all(0<e['tick']<=100 for e in damage)
        assert any(e['payload']['damage_type']=='lava' for e in damage)
        assert 0<actor['health']<200
    else:
        assert actor['position']==[.5,62,-12.5]
        assert actor['health']==200
        assert all(a['actors'][0]['position'][0::2]==[.5,-12.5] for a in rows)
        assert any(a['actors'][0]['velocity'][1]<0 for a in rows)
        assert all(a['actors'][0]['position'][1]>=62 for a in rows)
    return dict(case='lava' if lava else 'gravity_collision',status='PASS',ticks=100,
        health=actor['health'],position=actor['position'],events=len(events))

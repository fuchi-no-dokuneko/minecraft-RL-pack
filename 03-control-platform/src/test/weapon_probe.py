from gameplay_probe import GameplayProbe


class WeaponProbe(GameplayProbe):
    def setup(self):
        gun=dict(item_id='mc:tnt_cannon',count=1)
        self.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_stock=[gun],
            tnt_break_blocks=False,tnt_damage_scale=.1,tnt_speed_blocks_per_tick=2),actors=[
            dict(key='r',species='human_r',x=3,z=-14.5,yaw=0),
            dict(key='s1',species='human_s',x=3,z=-12),dict(key='s2',species='human_s',x=3,z=-10)]))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode='SPRINT'))
        self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
            human_r_uuid=self.frame['actor_uuid'],item=gun)))])
        self.step(61)


def canonical(events,actors):
    roles={a['actor_uuid']:i for i,a in enumerate(actors)};out=dict(fired=[],hits=[],damage=[])
    for e in events:
        p=e['payload'];kind=e['event_type']
        if kind=='TNT_FIRED':out['fired'].append(dict(tick=e['tick'],speed=p['speed'],weapon=p['weapon']))
        if kind=='TNT_HIT':out['hits'].append(dict(tick=e['tick'],kind=p['hit_kind'],position=p['position'],travelled=p['travelled']))
        if kind=='DAMAGE' and (p.get('weapon_snapshot') or {}).get('item_id')=='mc:tnt_cannon':
            out['damage'].append(dict(tick=e['tick'],victim=roles[p['actor_uuid']],source=roles[p['source_actor_uuid']],
                damage=p['damage'],weapon=p['weapon_snapshot'],life_index=p['life_index'],damage_type=p['damage_type']))
    out['damage'].sort(key=lambda d:d['victim'])
    assert len(out['fired'])==len(out['hits'])==1 and out['damage']
    assert all(d['source']==0 and d['damage']>0 for d in out['damage'])
    return out

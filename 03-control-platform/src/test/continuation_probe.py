from gameplay_probe import GameplayProbe


def state(world,normalize=False):
    from copy import deepcopy
    actors=deepcopy(sorted([
        {key:a.get(key) for key in ('actor_uuid','species','life_index','life_state',
            'position','velocity','health','max_health','skills')}
        for a in world['actors']],key=lambda a:a['actor_uuid']))
    deaths=deepcopy(sorted(world['deaths'],key=lambda d:(d['actor_uuid'],d['life_index'])))
    if normalize:
        # New episodes allocate fresh death IDs; compare their semantic identity.
        mapping={d['death_id']:[d['actor_uuid'],d['life_index'],d['death_tick']] for d in deaths}
        for actor in actors:
            key=actor['skills']['death_id']
            if key:
                assert mapping[key][0]==actor['actor_uuid']
                actor['skills']['death_id']=mapping[key]
        for death in deaths:death['death_id']=mapping[death['death_id']]
    return dict(tick=world['tick'],day_cycle=world['day_cycle'],actors=actors,deaths=deaths)


def same(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if isinstance(a,float):return abs(a-b)<=1e-6
    return a==b


class ContinuationProbe(GameplayProbe):
    def __init__(self,name,evidence,species='witch_r'):
        self.species=species;super().__init__(name,evidence)

    def prepare(self):
        if self.leases:self.release_actors()
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key=self.species.split('_')[0],species=self.species,x=-8.5,z=-12.5),
            dict(key='human',species='human_r',x=.5,z=-12.5)],
            config=dict(day_minutes=600,pickup_species=[])))
        self.acquire('human_r');self.call('SetConfig',dict(mode='SPRINT'))

    def sample(self,count):
        states=[]
        for _ in range(count):self.step(5);states.append(state(self.world,normalize=True))
        return states

    def decisions(self):
        return [dict(tick=e['tick'],type=e['event_type'],potion=e['payload'].get('potion_kind'),
            position=e['payload'].get('position')) for e in self.events() if e['event_type'] in
            ('POTION_THROW','POTION_HIT','BUILTIN_POTION_DECISION','SPAWN','DAMAGE','DEATH','CREEPER_EXPLODE')]

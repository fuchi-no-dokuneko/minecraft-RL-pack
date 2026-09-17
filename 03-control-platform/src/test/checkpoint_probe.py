import json
from pathlib import Path
from advancement_fixture import AdvancementWorld
from mc_platform.instances import InstanceManager


class CheckpointProbe(AdvancementWorld):
    def capture(self):
        self.call('Observe')
        result=dict(world=self.world.copy(),storage=self.call('GetStorage'),
            advancements={k:self.query(self.actor('human_r')['actor_uuid'],k)
                for k in ('minecraft:story/root','mc:soul_trade')})
        region=dict(dimension_id='minecraft:overworld',xmin=2,ymin=64,zmin=-6,xmax=5,ymax=67,zmax=-5)
        result['blocks']=self.call('GetRegionSnapshot',dict(region=region,fields=['blocks'],
            required_fields=['blocks']))['records']
        return result

    def restart(self,name):
        self.heartbeat.close();self.client.close()
        manager=InstanceManager(Path.cwd())
        composition=manager.status('b').get('composition','control')
        manager.stop('b');state=manager.start('b',25566,composition)
        print('RESTART',state['incarnation'],flush=True)
        return CheckpointProbe('b',name)


def compare(before,after):
    a,b=before['world'],after['world']
    assert b['incarnation']==a['incarnation']+1
    assert b['load_kind']=='CLEAN_RELOAD' and b['mode']=='FROZEN'
    for k in ('world_uuid','episode_id','tick','day_cycle','effective_config','ground_souls',
              'deaths','damage_ledger','transactions','occupancy','visited_cells','spawn'):
        assert a[k]==b[k],k
    assert before['advancements']==after['advancements'],'advancements'
    assert before['blocks']==after['blocks'],'blocks'
    assert before['storage']['items']==after['storage']['items'],'storage'
    assert len(a['actors'])==len(b['actors'])
    actors={v['actor_uuid']:v for v in b['actors']}
    for actor in a['actors']:
        other=actors[actor['actor_uuid']]
        for k in ('entity_uuid','life_index','life_state','entity_age','health','max_health',
                  'position','velocity','skills','inventory','food','exhaustion','simulation_updates','patrol',
                  'attributes','attack_damage','armor','limb_animation'):
            assert actor.get(k)==other.get(k),(actor['species'],k,actor.get(k),other.get(k))
        assert other['actor_session_id']=='','stale actor lease'


def save(name,value):
    Path(f'fan-out/{name}.json').write_text(json.dumps(value,indent=2))

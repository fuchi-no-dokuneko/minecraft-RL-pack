import json
from pathlib import Path
from damage_probe import DamageProbe
from mc_platform.instances import InstanceManager


def potion(item='splash_potion',kind='poison'):
    return dict(item_id='minecraft:'+item,count=1,components={
        'minecraft:potion_contents':{'potion':'minecraft:'+kind}})


def save(name,value):
    Path('fan-out/'+name+'.json').write_text(json.dumps(value,indent=2))


class EffectProbe(DamageProbe):
    def setup(self,stock,far=False,third=False):
        for frame in self.leases:self.call('ReleaseActor',dict(frame,next_mode='EXTERNAL_WAIT'))
        self.leases.clear()
        positions=[(.5,-15),(.5,-2.5)] if far else [(-8.5,-12.5),(-6.5,-12.5)]
        if third:positions.append((-6.5,-14.5))
        self.call('Reset',dict(scene='gameplay',actors=[dict(key=str(i),species='human_r',x=x,z=z)
            for i,(x,z) in enumerate(positions)],config=dict(initial_stock=stock)))
        frames=[]
        for x,z in positions:
            a=next(a for a in self.world['actors'] if abs(a['position'][0]-x)<.01 and abs(a['position'][2]-z)<.01)
            r=self.call('AcquireActor',dict(actor_uuid=a['actor_uuid'],controller_id='effect-uat'))
            frame=dict(actor_uuid=a['actor_uuid'],actor_session_id=r['actor_session_id'])
            self.leases.append(frame);frames.append(frame)
        self.call('SetConfig',dict(mode='SPRINT'));self.step(65)
        return frames

    def launch(self,frame,item,yaw=270):
        self.withdraw(frame,item)
        slot=next(i['slot'] for a in self.world['actors'] if a['actor_uuid']==frame['actor_uuid']
            for i in a['inventory'] if i['stack']['item_id']==item['item_id'])
        self.interact(frame,'select_slot',slot=slot)
        self.interact(frame,'use_item',look=dict(yaw=yaw,pitch=60))
        return self.world['tick']

    def effect(self,actor,effect='minecraft:poison'):
        e=next(e for e in self.entities() if e.get('actor',{}).get('actor_uuid')==actor)
        return next(v for v in e['nbt'].get('active_effects',[]) if v['id']==effect)

    def restart(self,name):
        self.heartbeat.close();self.client.close()
        manager=InstanceManager(Path.cwd());manager.stop('b');state=manager.start('b',25566,'control')
        print('RESTART',state['incarnation'],flush=True)
        return EffectProbe('b',name)


def assert_origin(events,source,weapon):
    assert events
    for e in events:
        p=e['payload'];assert p['source_actor_uuid']==source and p['source_life_index']==1,p
        assert p['source_kind']=='ACTOR' and p['weapon_snapshot']['item_id']==weapon,p
        assert p['attack_tick']<e['tick'] and p['weapon_snapshot_coverage']=='COMPLETE',p
        assert p['effect_id'] in ('minecraft:poison','minecraft:wither'),p

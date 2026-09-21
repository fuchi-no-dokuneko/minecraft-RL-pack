from gameplay_probe import GameplayProbe
from recipe_fixture import action


class FlightProbe(GameplayProbe):
    def use(self,op,**args):return action(self,self.frame,op,**args)

    def setup(self,mode='SPRINT',equipped=True,damage=0):
        self.release_actors();item=dict(item_id='minecraft:elytra',count=1,components={'minecraft:damage':damage})
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='r',species='human_r',x=.5,z=-12.5,yaw=0)],
            config=dict(initial_stock=[item])))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode=mode))
        if equipped:
            self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
                human_r_uuid=self.frame['actor_uuid'],item=item)))])
            self.step(1,[self.use('use_item')])
            assert any(v['slot']==38 and v['stack']['item_id']=='minecraft:elytra' for v in self.actor('human_r')['inventory'])
        else:self.step(2)
        return self.actor('human_r')

    def jump(self):
        return self.step(1,[dict(self.frame,move=dict(world_dx=0,world_dz=0,jump=True,sprint=False,sneak=False))])

    def selected(self):
        a=self.actor('human_r')
        return {k:a[k] for k in ('position','velocity','body','health','eye_height','entity_age','simulation_updates','inventory')}

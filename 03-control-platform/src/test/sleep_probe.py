from gameplay_probe import GameplayProbe
from recipe_fixture import action


class SleepProbe(GameplayProbe):
    def use(self,operation,**args):return action(self,self.frame,operation,**args)

    def sleep_state(self):return self.actor('human_r')['body']['sleep']

    def setup(self,mode='SPRINT',solo=False,night=True):
        self.release_actors();bed=dict(item_id='minecraft:white_bed',count=1)
        actors=[dict(key='r',species='human_r',x=.5,z=-13.5)]
        if not solo:actors.append(dict(key='s',species='human_s',x=-8.5,z=-14.5))
        self.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(
            initial_stock=[bed],day_minutes=1/1200 if night else 10,night_minutes=[1])))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode=mode))
        self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
            human_r_uuid=self.frame['actor_uuid'],item=bed)))])
        self.step(1,[dict(self.use('interact_block',x=0,y=63,z=-12,face='UP'),look=dict(yaw=0,pitch=40))])
        assert self.actor('human_r')['inventory']==[]
        if night:self.step(80)
        return self.sleep_state()

    def enter(self):return self.step(1,[self.use('interact_block',x=0,y=64,z=-12,face='NORTH')])

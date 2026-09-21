from gameplay_probe import GameplayProbe
from recipe_fixture import action

SWORD=dict(item_id='minecraft:iron_sword',count=1,components={'minecraft:damage':7,
    'minecraft:enchantments':{'levels':{'minecraft:sharpness':2}}})
ARMOR=dict(item_id='minecraft:iron_chestplate',count=1,components={'minecraft:damage':9})


class ItemFlowProbe(GameplayProbe):
    def use(self,op,**args):return action(self,self.frame,op,**args)

    def setup(self):
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='r',species='human_r',x=5.5,z=-12.5,souls=20)],
            config=dict(initial_stock=[ARMOR,dict(item_id='minecraft:crossbow',count=1),dict(item_id='minecraft:tnt',count=1)],
            purchase_buckets=[dict(bucket_id='sword',min_souls=10,items=[dict(value=SWORD,weight=1)])],
            tnt_break_blocks=False,tnt_damage_scale=.1)))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode='SPRINT'))

    def storage(self,item,op):
        return self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation=op,
            human_r_uuid=self.frame['actor_uuid'],item=item)))])

    def stack(self,item):
        return next(v for v in self.actor('human_r')['inventory'] if v['stack']['item_id']==item)

    def click(self,slot,kind='QUICK_MOVE'):
        return self.step(1,[self.use('slot_click',slot=slot,button=0,slot_action=kind)])

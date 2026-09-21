from gameplay_probe import GameplayProbe
from recipe_fixture import action


class TradeProbe(GameplayProbe):
    def use(self,op,**args):return action(self,self.frame,op,**args)

    def screen(self):return self.actor('human_r')['player_screen']

    def setup(self,mode='SPRINT',open_menu=True,wealth=6):
        self.release_actors()
        offers=[dict(buy=dict(id='minecraft:emerald',count=2),sell=dict(id='minecraft:bread',count=3),
            uses=0,maxUses=2,xp=1,priceMultiplier=0),dict(buy=dict(id='minecraft:wheat',count=4),
            buyB=dict(id='minecraft:emerald',count=1),sell=dict(id='minecraft:iron_sword',count=1,
            components={'minecraft:damage':3,'minecraft:enchantments':{'levels':{'minecraft:unbreaking':1}}}),
            uses=0,maxUses=1,xp=2,priceMultiplier=0)]
        villager=dict(id='minecraft:villager',NoAI=True,PersistenceRequired=True,
            VillagerData=dict(type='minecraft:plains',profession='minecraft:farmer',level=1),Offers=dict(Recipes=offers))
        egg=dict(item_id='minecraft:villager_spawn_egg',count=1,components={'minecraft:entity_data':villager})
        stock=[egg,dict(item_id='minecraft:emerald',count=wealth),dict(item_id='minecraft:wheat',count=8)]
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='r',species='human_r',x=-9.5,z=-14.5)],
            config=dict(initial_stock=stock)))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode=mode))
        for i,item in enumerate(stock):
            self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
                human_r_uuid=self.frame['actor_uuid'],item=item)))])
            if i==0:self.step(1,[self.use('interact_block',x=-10,y=63,z=-12,face='UP')])
        self.merchant=next(e for e in self.entities() if e.get('entity_type')=='minecraft:villager')
        self.step(1,[dict(self.frame,look=dict(yaw=0,pitch=12))])
        if open_menu:self.open()
        return self.screen()

    def open(self):
        self.step(1,[self.use('interact_entity',entity_uuid=self.merchant['entity_uuid'])])
        assert self.screen()['type']=='minecraft:merchant'
        assert self.screen()['merchant']['level']==1 and self.screen()['merchant']['leveled']

    def take(self):return self.step(1,[self.use('slot_click',slot=2,button=0,slot_action='QUICK_MOVE')])

    def count(self,item):
        return sum(v['stack']['count'] for v in self.actor('human_r')['inventory'] if v['stack']['item_id']==item)

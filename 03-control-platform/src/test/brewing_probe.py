from gameplay_probe import GameplayProbe
from recipe_fixture import action


class BrewingProbe(GameplayProbe):
    def screen(self):return self.actor('human_r')['player_screen']

    def use(self,operation,**args):return action(self,self.frame,operation,**args)

    def slot(self,index):
        return next((v['stack'] for v in self.screen()['slots'] if v['slot']==index),None)

    def insert(self,item):
        index=next(v['slot'] for v in self.screen()['slots'] if v['slot']>=5 and v['stack']['item_id']=='minecraft:'+item)
        self.step(1,[self.use('slot_click',slot=index,button=0,slot_action='QUICK_MOVE')])

    def setup(self,mode='SPRINT',opened=True):
        self.release_actors()
        stock=[dict(item_id='minecraft:potion',count=3,components={'minecraft:potion_contents':{'potion':'minecraft:water'}})]
        stock.extend(dict(item_id='minecraft:'+item,count=1) for item in
            ('blaze_powder','nether_wart','glistering_melon_slice','gunpowder'))
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],
            config=dict(initial_stock=stock,day_minutes=600,
                scene_blocks=[dict(block='minecraft:brewing_stand',x=0,y=64,z=-11)])))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode=mode))
        for item in stock:self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(
            operation='withdraw',human_r_uuid=self.frame['actor_uuid'],item=item)))])
        self.step(1,[dict(self.frame,look=dict(yaw=0,pitch=30))])
        if opened:self.open()

    def open(self):
        self.step(1,[self.use('interact_block',x=0,y=64,z=-11,face='NORTH')])
        assert self.screen()['type']=='minecraft:brewing_stand'

    def fill(self,fuel=True):
        for _ in range(3):self.insert('potion')
        if fuel:self.insert('blaze_powder')
        self.insert('nether_wart')

    def potions(self):return [self.slot(i) for i in range(3)]

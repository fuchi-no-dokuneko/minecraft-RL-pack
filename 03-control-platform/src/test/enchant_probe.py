from gameplay_probe import GameplayProbe


class EnchantProbe(GameplayProbe):
    def use(self,operation,**args):
        view=self.actor('human_r')['player_screen']
        return dict(self.frame,operation=dict(action_type='player_interact',
            args=dict(operation_id=operation,sync_id=view['sync_id'],**args)))

    def withdraw(self,item):
        self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
            human_r_uuid=self.frame['actor_uuid'],item=item)))])

    def setup(self,mode='SPRINT',experience=True,lapis=True):
        self.release_actors()
        bottle=dict(item_id='minecraft:experience_bottle',count=8,components={})
        sword=dict(item_id='minecraft:iron_sword',count=1,components={})
        stone=dict(item_id='minecraft:lapis_lazuli',count=3,components={})
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='r',species='human_r',x=-9.5,z=-14.5)],
            config=dict(initial_stock=[bottle,sword,stone],scene_blocks=[dict(x=-10,y=64,z=-12,block='minecraft:enchanting_table')])))
        self.frame=self.acquire('human_r');self.call('SetConfig',dict(mode=mode))
        if experience:
            self.withdraw(bottle)
            for _ in range(8):self.step(40,[dict(self.use('use_item'),look=dict(yaw=0,pitch=90))])
        self.withdraw(sword)
        if lapis:self.withdraw(stone)
        self.step(1,[self.use('interact_block',x=-10,y=64,z=-12,face='NORTH')])
        assert self.actor('human_r')['player_screen']['type']=='minecraft:enchantment'
        for item in (sword,stone) if lapis else (sword,):
            view=self.actor('human_r')['player_screen']
            slot=next(v['slot'] for v in view['slots'] if v['stack']['item_id']==item['item_id'])
            self.step(1,[self.use('slot_click',slot=slot,button=0,slot_action='QUICK_MOVE')])
        return self.actor('human_r')

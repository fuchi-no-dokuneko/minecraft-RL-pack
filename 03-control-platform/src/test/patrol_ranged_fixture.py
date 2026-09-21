from patrol_fixture import PatrolWorld


class RangedPatrol(PatrolWorld):
    def interact(self,frame,operation,**args):
        return self.step(1,[dict(frame,look=dict(yaw=0,pitch=0),operation=dict(
            action_type='player_interact',args=dict(operation_id=operation,**args)))])

    def prepare(self,weapon):
        stock=[dict(item_id='minecraft:'+weapon,count=1),dict(item_id='minecraft:arrow',count=8)]
        self.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_stock=stock,
            initial_potions=0,species_attributes=dict(witch_r=dict(max_health=200))),actors=[
            dict(key='r',species='human_r',x=3.5,z=-15),
            dict(key='s',species='human_s',x=3.5,z=-12.5),
            dict(key='target',species='witch_r',x=-14.5,z=-12.5)]))
        self.call('SetConfig',dict(mode='SPRINT'))
        r=self.acquire('human_r');w=self.acquire('witch_r')
        for item,z in zip(stock,(-11.5,-13)):
            self.step(1,[dict(r,operation=dict(action_type='storage',args=dict(
                operation='withdraw',human_r_uuid=r['actor_uuid'],item=item)))])
            self.interact(r,'drop',all=True)
            self.patrol(r,[(3.5,z)],loop=False);self.step(100)
        s=self.actor('human_s');inv=[i['stack'] for i in s['inventory']]
        assert {i['item_id'] for i in inv}=={i['item_id'] for i in stock},inv
        assert next(i['count'] for i in inv if i['item_id']=='minecraft:arrow')==8
        self.step(20,[dict(w,move=dict(world_dx=1,world_dz=0))])
        return r,w

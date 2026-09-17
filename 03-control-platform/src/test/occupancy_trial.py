from gameplay_probe import GameplayProbe,cell

REGION=dict(dimension_id='minecraft:overworld',xmin=-5,xmax=5,ymin=64,ymax=68,zmin=-15,zmax=-5)


class OccupancyTrial(GameplayProbe):
    def reset_scene(self):
        self.release_actors()
        actors=[dict(key='walker',species='witch_r',x=-4.5,z=-12.5),
            dict(key='pen-a',species='witch_r',x=2.35,z=-12.65),
            dict(key='pen-b',species='witch_r',x=2.65,z=-12.35)]
        blocks=cell(2,-13)+[dict(x=-2,y=64,z=-13,block='minecraft:campfire',properties=dict(lit='true'))]
        self.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(
            scene_blocks=blocks,initial_potions=0,pickup_species=[])))
        self.call('SetConfig',dict(mode='SPRINT'))
        for actor in self.world['actors']:
            value=self.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='occupancy'))
            self.leases.append(dict(actor_uuid=actor['actor_uuid'],actor_session_id=value['actor_session_id']))
        self.walker=self.leases[0]['actor_uuid']
        return self.row()

    def walking(self):return next(a for a in self.world['actors'] if a['actor_uuid']==self.walker)

    def go(self,ticks,dx=0):
        frames=[dict(v) for v in self.leases]
        frames[0]['move']=dict(world_dx=dx,world_dz=0)
        return self.step(ticks,frames)

    def row(self):
        result=self.call('GetOccupancy',dict(region=REGION))
        return dict(result['species']['witch_r'],tick=result['tick'],snapshot_id=result['snapshot_id'])

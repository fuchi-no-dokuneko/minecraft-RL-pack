import time
from gameplay_probe import GameplayProbe
from reset_baseline_case import BLOCKS,SWORD

FIELDS=['blocks','block_entities','containers','living_entities','items','equipment','redstone',
        'scheduled_updates','light','terrain','module_state']
REGION=dict(dimension_id='minecraft:overworld',xmin=-1,ymin=63,zmin=-15,xmax=6,ymax=68,zmax=-8)


class RegionProbe(GameplayProbe):
    def setup(self):
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='r',species='human_r',x=.5,z=-14.5,souls=20),
            dict(key='w',species='witch_r',x=4.5,z=-14.5)],config=dict(
                scene_blocks=BLOCKS+[dict(x=5,y=64,z=-12,block='minecraft:repeater',properties={'delay':'4'})],
                initial_stock=[SWORD,dict(item_id='mc:tnt_cannon',count=1)],pickup_species=[],day_minutes=600)))
        self.frame=self.acquire('human_r');witch=self.acquire('witch_r')
        self.step(1,[dict(self.frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
            human_r_uuid=self.frame['actor_uuid'],item=dict(item_id='mc:tnt_cannon',count=1))))])
        self.step(1,[dict(self.frame,operation=dict(action_type='drop_souls',args=dict(amount=2))),
            dict(witch,operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=0,z=1))))])
        self.step(1,[dict(self.frame,look=dict(yaw=0,pitch=0),operation=dict(action_type='fire_tnt',args={}))])
        self.call('AddSpawnEffect',dict(region_id='score',multiplier=2,duration_ticks=1200))

    def snapshot(self):
        end=time.monotonic()+10
        while True:
            page=self.call('GetRegionSnapshot',dict(region=REGION,fields=FIELDS,page_size=256))
            if all(page['coverage'][f]=='COMPLETE' for f in FIELDS):return page
            assert time.monotonic()<end,page['gaps'];time.sleep(.05)

    def pages(self,first,size=256):
        rows=list(first['records']);page=first
        while page['next_cursor'] is not None:
            page=self.call('GetRegionSnapshot',dict(snapshot_id=first['snapshot_id'],cursor=page['next_cursor'],page_size=size))
            assert page['snapshot_id']==first['snapshot_id'] and page['tick']==first['tick']
            assert page['region']==first['region'] and page['total_records']==first['total_records']
            rows.extend(page['records'])
        assert len(rows)==first['total_records'];return rows

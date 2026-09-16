from live_session import LiveWorld


class GameplayProbe(LiveWorld):
    def events(self,after=0):
        records=[]
        while True:
            page=self.call('GetEvents',dict(after=after))['events']
            records.extend(page)
            if len(page)<100:return records
            after=page[-1]['event_seq']

    def advance(self,target):
        assert target>=self.world['tick']
        while self.world['tick']<target:self.step(min(1000,target-self.world['tick']))

    def identities(self):
        return {a['actor_uuid']:a for a in self.world['actors']}

    def entities(self):
        region=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=16,ymin=63,ymax=72,zmin=-16,zmax=16)
        page=self.call('GetRegionSnapshot',dict(region=region,fields=['living_entities','equipment'],
            required_fields=['living_entities'],page_size=256))
        result=list(page['records'])
        while page.get('next_cursor') is not None:
            page=self.call('GetRegionSnapshot',dict(snapshot_id=page['snapshot_id'],
                cursor=page['next_cursor'],page_size=256));result.extend(page['records'])
        return result

    def cast(self,frame,kind,direction,ticks=1):
        return self.step(ticks,[dict(frame,operation=dict(action_type='cast_potion',args=dict(
            potion_kind=kind,launch_direction=dict(zip(('x','y','z'),direction)))))])


def cell(x,z,block='minecraft:glass'):
    return [dict(x=bx,y=y,z=bz,block=block) for y in range(64,68)
        for bx in range(x-1,x+2) for bz in range(z-1,z+2) if (bx,bz)!=(x,z)]

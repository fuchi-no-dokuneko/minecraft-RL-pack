from live_session import LiveWorld


class PortalWorld(LiveWorld):
    def prepare(self):
        blocks=[dict(x=x,y=y,z=-13,block='minecraft:obsidian')
            for x in range(2,6) for y in range(63,68) if x in (2,5) or y in (63,67)]
        blocks += [dict(x=x,y=y,z=-13,block='minecraft:nether_portal',properties=dict(axis='x'))
            for x in (3,4) for y in range(64,67)]
        self.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='traveler',species='human_r',x=3.5,z=-12.5),
            dict(key='home',species='human_s',x=-10.5,z=-12.5)],config=dict(scene_blocks=blocks)))
        self.call('SetConfig',dict(mode='SPRINT'))
        frame=self.acquire('human_r');self.call('Observe');return frame

    def events(self):
        result=[];cursor=0
        while True:
            page=self.call('GetEvents',dict(after=cursor))['events']
            if not page:return result
            result.extend(page);cursor=page[-1]['event_seq']

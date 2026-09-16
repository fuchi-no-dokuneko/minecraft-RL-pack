from live_session import LiveWorld


class PatrolWorld(LiveWorld):
    def reset(self, blocked=False):
        blocks=[dict(x=x,y=y,z=-13,block="minecraft:stone")
                for x in range(-16,16) for y in range(64,68)] if blocked else []
        self.call("Reset",dict(scene="gameplay",actors=[
            dict(key="r",species="human_r",x=10,z=-14),
            dict(key="s",species="human_s",x=-10.5,z=-15)],
            config=dict(scene_blocks=blocks)))
        return self.acquire("human_r")

    def patrol(self, frame, points=None, loop=True, dwell=20):
        points=points or [(-10.5,-12.5),(-6.5,-12.5),(-6.5,-15)]
        return self.step(1,[dict(frame,operation=dict(action_type="set_patrol",args=dict(
            human_s_uuid=self.actor("human_s")["actor_uuid"],
            waypoints=[dict(x=x,y=64,z=z) for x,z in points],dwell_ticks=dwell,loop=loop)))])

    def events(self):
        out=[];cursor=0
        while True:
            batch=self.call("GetEvents",dict(after=cursor))["events"]
            if not batch:return out
            out.extend(batch);cursor=batch[-1]["event_seq"]

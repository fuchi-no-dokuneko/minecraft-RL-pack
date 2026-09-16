from live_session import LiveWorld


class AdvancementWorld(LiveWorld):
    def query(self, actor, advancement):
        result = self.call("GetAdvancements", dict(actor_uuid=actor,
                           advancement_id=advancement))
        return result["advancements"][0]

    def control(self, actor):
        result = self.call("AcquireActor", dict(actor_uuid=actor, controller_id="uat"))
        frame = dict(actor_uuid=actor, actor_session_id=result["actor_session_id"])
        self.leases.append(frame)
        return frame

    def item(self, frame, item):
        self.step(1, [dict(frame, operation=dict(action_type="storage", args=dict(
            operation="withdraw", human_r_uuid=frame["actor_uuid"], item=item)))])

    def respawn(self, frame, **kwargs):
        return self.step(1, [dict(frame, operation=dict(action_type="player_interact",
                         args=dict(operation_id="respawn")))], **kwargs)

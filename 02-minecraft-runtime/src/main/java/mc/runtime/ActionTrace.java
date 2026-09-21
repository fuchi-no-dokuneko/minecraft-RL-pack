package mc.runtime;

import com.google.gson.*;

public final class ActionTrace {
    public static JsonObject annotate(Core c,JsonObject data) {
        var frame=data.getAsJsonObject("frame");
        var actor=c.actors.all.get(frame.get("actor_uuid").getAsString());
        data.addProperty("game_thread",c.server.isOnThread());
        data.addProperty("thread_name",Thread.currentThread().getName());
        if(actor!=null)data.add("position_before",new Gson().toJsonTree(new double[]{
            actor.entity.getX(),actor.entity.getY(),actor.entity.getZ()}));
        return data;
    }
    public static void step(Core c) {
        var clock=c.clock;
        if(clock.pending==null||clock.tick!=clock.start+1)return;
        var body=JsonParser.parseString(clock.pending.getBodyJson()).getAsJsonObject();
        var frames=body.getAsJsonObject("args").getAsJsonArray("actions");
        if(frames==null)return;
        for(var frame:frames) {
            var event=Events.fields("request_id",clock.pending.getIdentity().getRequestId(),
                "env_session_id",body.get("env_session_id"),"frame",frame.deepCopy(),
                "applied_tick",clock.tick,"input_end_tick",clock.target);
            c.events.emit("ACTOR_ACTION",annotate(c,event));
        }
    }
}

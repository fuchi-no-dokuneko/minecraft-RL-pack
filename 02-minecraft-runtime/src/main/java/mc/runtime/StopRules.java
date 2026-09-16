package mc.runtime;

import com.google.gson.*;

public final class StopRules {
    final Core core;
    public boolean castle;
    public long limit;
    public String actor="",completed="";
    public StopRules(Core c){core=c;castle=true;limit=2000;}
    public static void validate(JsonObject j) {
        if(j.has("tick_limit")&&(j.get("tick_limit").getAsDouble()%1!=0||j.get("tick_limit").getAsLong()<1))
            throw new IllegalArgumentException("CONFIG_INVALID");
        if(j.has("castle_success")&&!j.getAsJsonPrimitive("castle_success").isBoolean())throw new IllegalArgumentException("CONFIG_INVALID");
    }
    public void reset(JsonObject args) {
        castle=core.scene.equals("castle_smoke");limit=castle?2000:Long.MAX_VALUE;actor="";completed="";
        if(args.has("stop_spec")) {
            var s=args.getAsJsonObject("stop_spec");
            if(s.has("tick_limit"))limit=s.get("tick_limit").getAsLong();
            if(s.has("castle_success"))castle=s.get("castle_success").getAsBoolean();
            if(s.has("actor_uuid"))actor=s.get("actor_uuid").getAsString();
        }
        if(castle&&actor.isEmpty())actor=core.actors.all.values().stream().filter(a->a.species.equals("witch_r")).findFirst().map(a->a.id).orElse("");
    }
    public String reason() {
        if(castle&&core.metrics.success())return "SUCCESS";
        var a=core.actors.all.get(actor);if(a!=null&&!a.entity.isAlive())return "ACTOR_DEAD";
        return core.clock.tick>=limit?"TIME_LIMIT":"";
    }
}

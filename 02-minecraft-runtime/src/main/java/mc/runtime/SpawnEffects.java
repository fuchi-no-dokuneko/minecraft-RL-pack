package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class SpawnEffects {
    record Effect(String id,String region,double multiplier,long until,String source){}
    final Core core;final List<Effect> entries=new ArrayList<>();
    public SpawnEffects(Core c){core=c;}
    public double multiplier(String region){return entries.stream().filter(e->e.region.equals(region)).mapToDouble(Effect::multiplier).max().orElse(1);}
    public void validate(JsonObject args) {
        String id=args.get("region_id").getAsString();core.spawns.require(id);
        SpawnRules.finite(args.get("multiplier"));SpawnRules.integer(args.get("duration_ticks"),1,Integer.MAX_VALUE);
        check(core.rules,id,Math.max(multiplier(id),args.get("multiplier").getAsDouble()));
    }
    void check(Rules rules,String region,double multiplier) {
        for(var r:SpawnRegion.read(rules))if(r.id().equals(region))for(String s:Species.MONSTERS)
            if(SpawnRules.rate(rules.data,s)*r.multiplier(s)*multiplier>SpawnRules.MAX_RATE)SpawnRules.bad();
    }
    public void validateRules(Rules rules){for(var e:entries)check(rules,e.region,e.multiplier);}
    public void add(JsonObject args,String source,String requestId) {
        var e=new Effect(UUID.randomUUID().toString(),args.get("region_id").getAsString(),args.get("multiplier").getAsDouble(),
            core.clock.tick+args.get("duration_ticks").getAsLong(),source);
        entries.add(e);var event=json(e);event.addProperty("request_id",requestId);core.events.emit("SPAWN_EFFECT_CREATED",event);
    }
    public void expire() {
        var expired=entries.stream().filter(e->e.until<=core.clock.tick).toList();
        expired.forEach(e->core.events.emit("SPAWN_EFFECT_EXPIRED",json(e)));entries.removeAll(expired);
    }
    JsonObject json(Effect e){return Events.fields("effect_id",e.id,"region_id",e.region,"multiplier",e.multiplier,"until_tick",e.until,"source",e.source);}
    public JsonArray json(){var a=new JsonArray();entries.forEach(e->a.add(json(e)));return a;}
}

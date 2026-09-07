package lab.minecraft;

import com.google.gson.*;
import java.util.Map;

public final class Revival {
    public static void death(Hub h,Actor actor){
        JsonObject record=ActorSnapshot.get(actor);record.addProperty("death_tick",h.tick());
        record.addProperty("consumed",false);h.deaths.put(actor.data.actor_id,record);
        h.event("death",record);
    }
    public static void revive(Hub h,Actor caster,String id){
        JsonObject record=h.deaths.get(id);
        if(record==null)throw new IllegalArgumentException("NO_DEATH_RECORD");
        if(record.get("consumed").getAsBoolean())throw new IllegalArgumentException("RECORD_CONSUMED");
        if(record.get("revivals").getAsInt()>=1)throw new IllegalArgumentException("REVIVAL_LIMIT:1");
        double x=record.get("x").getAsDouble(),z=record.get("z").getAsDouble();
        if(Math.hypot(caster.getX()-x,caster.getZ()-z)>8)throw new IllegalArgumentException("OUT_OF_RANGE");
        Actor a=Scene.spawn(h,id,record.get("species_id").getAsString(),record.get("variant_id").getAsString(),
            record.get("max_health").getAsInt(),x,z,record.get("faction").getAsString());
        a.data=Json.GSON.fromJson(record,ActorData.class);a.data.revivals++;a.data.lease="";
        a.setHealth(a.getMaxHealth()*.5f);record.addProperty("consumed",true);
        h.event("revival",Map.of("actor_id",id,"uuid",a.getUuidAsString(),"death_tick",record.get("death_tick")));
    }
}

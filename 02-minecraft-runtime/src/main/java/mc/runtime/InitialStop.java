package mc.runtime;

import com.google.gson.*;
import java.util.UUID;

public final class InitialStop {
    public static void validate(Core c,String scene,Rules rules,JsonArray layout,JsonObject args) {
        if(layout==null)return;
        var spec=args.has("stop_spec")?args.getAsJsonObject("stop_spec"):new JsonObject();
        boolean castle=spec.has("castle_success")?spec.get("castle_success").getAsBoolean():scene.equals("castle_smoke");
        String actor=spec.has("actor_uuid")?spec.get("actor_uuid").getAsString():"";
        for(var item:layout) {
            var a=item.getAsJsonObject();String species=a.get("species").getAsString();
            String id=UUID.nameUUIDFromBytes((c.worldId+":"+a.get("key").getAsString()).getBytes()).toString();
            if(castle&&actor.isEmpty()&&species.equals("witch_r"))actor=id;
            boolean dead=a.has("dead")&&a.get("dead").getAsBoolean();
            if(dead&&actor.equals(id)||!dead&&castle&&CastleGoal.eligible(rules,species)&&
                CastleGoal.contains(rules,a.get("x").getAsDouble(),a.has("y")?a.get("y").getAsDouble():WorldSettings.ground(rules),a.get("z").getAsDouble()))
                throw new IllegalArgumentException("SCENE_START_TERMINAL");
        }
    }
}

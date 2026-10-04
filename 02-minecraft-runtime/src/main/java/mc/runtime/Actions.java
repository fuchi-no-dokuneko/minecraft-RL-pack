package mc.runtime;

import com.google.gson.*;
import java.util.*;

public final class Actions {
    public static void validate(Core core,JsonArray frames) {
        core.economy.begin();
        core.storage.begin();
        core.souls.budget.clear();
        Set<String> seen=new HashSet<>();
        for(var item:frames) {
            var f=item.getAsJsonObject();String id=f.get("actor_uuid").getAsString();
            var a=core.actors.require(id);
            if(!seen.add(id))throw new IllegalArgumentException("CONFIG_INVALID");
            if(!a.session.equals(f.get("actor_session_id").getAsString())||a.session.isEmpty())
                throw new IllegalArgumentException("CONTROL_CONFLICT");
            if(!a.entity.isAlive()&&!HumanLife.respawnFrame(a,f))throw new IllegalArgumentException("ACTOR_DEAD");
            if(f.has("operation"))Operations.validate(core,a,f.getAsJsonObject("operation"));
            if(f.has("move")) {
                var m=f.getAsJsonObject("move");double x=m.get("world_dx").getAsDouble(),z=m.get("world_dz").getAsDouble();
                if(!Double.isFinite(x+z)||x*x+z*z>1.000000001)throw new IllegalArgumentException("CONFIG_INVALID");
                for(String k:List.of("jump","sprint","sneak"))
                    if(m.has(k)&&m.get(k).getAsBoolean()&&!a.species.equals("human_r"))throw new IllegalArgumentException("ACTION_UNSUPPORTED");
            }
        }
    }
    public static void apply(Core core,JsonArray frames,String requestId) {
        core.economy.commit();
        core.storage.commit();
        for(var item:frames) {
            var f=item.getAsJsonObject();var a=core.actors.require(f.get("actor_uuid").getAsString());
            Actors.clear(a);
            if(f.has("look")) {var l=f.getAsJsonObject("look");
                float yaw=l.get("yaw").getAsFloat();
                a.entity.setYaw(yaw);a.entity.setHeadYaw(yaw);a.entity.bodyYaw=yaw;
                a.entity.setPitch(l.get("pitch").getAsFloat());}
            if(f.has("move")) {var m=f.getAsJsonObject("move");
                a.dx=m.get("world_dx").getAsDouble();a.dz=m.get("world_dz").getAsDouble();
                a.jump=m.has("jump")&&m.get("jump").getAsBoolean();a.sprint=m.has("sprint")&&m.get("sprint").getAsBoolean();
                a.sneak=m.has("sneak")&&m.get("sneak").getAsBoolean();}
            if(f.has("operation")){a.skills.operation=f.getAsJsonObject("operation");a.skills.requestId=requestId;}
            a.source="EXTERNAL_ACTIVE";
        }
    }
}

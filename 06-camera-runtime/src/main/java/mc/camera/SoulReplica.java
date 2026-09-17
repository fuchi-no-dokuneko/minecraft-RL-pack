package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.ExperienceOrbEntity;
import net.minecraft.entity.Entity;
import java.util.*;

public final class SoulReplica {
    static net.minecraft.client.world.ClientWorld world;
    static final Map<Integer,String> bound=new HashMap<>();
    public static boolean isBound(Entity e) {
        return e.getWorld()==world&&e.getUuidAsString().equals(bound.get(e.getId()));
    }
    public static boolean apply(MinecraftClient c,JsonObject view) {
        if(world!=c.world){world=c.world;bound.clear();}
        if(!view.has("soul_orbs"))return true;
        var live=new HashSet<Integer>();
        for(var v:view.getAsJsonArray("soul_orbs"))live.add(v.getAsJsonObject().get("entity_id").getAsInt());
        bound.entrySet().removeIf(entry->{
            if(live.contains(entry.getKey()))return false;
            var e=c.world.getEntityById(entry.getKey());
            if(e!=null&&e.getUuidAsString().equals(entry.getValue()))c.world.removeEntity(e.getId(),Entity.RemovalReason.DISCARDED);
            return true;
        });
        for(var v:view.getAsJsonArray("soul_orbs")) {
            var row=v.getAsJsonObject();int id=row.get("entity_id").getAsInt();
            if(!(c.world.getEntityById(id) instanceof ExperienceOrbEntity orb))return false;
            // Vanilla XP spawn packets carry an entity ID but no UUID.
            bound.put(id,orb.getUuidAsString());
            ReplicaPose.apply(orb,row);orb.setVelocity(0,0,0);
        }
        return true;
    }
    public static JsonArray read(MinecraftClient c,JsonObject view) {
        var out=new JsonArray();if(!view.has("soul_orbs"))return out;
        for(var v:view.getAsJsonArray("soul_orbs")) {
            var row=v.getAsJsonObject();var e=c.world.getEntityById(row.get("entity_id").getAsInt());
            if(!(e instanceof ExperienceOrbEntity))continue;
            var actual=new JsonObject();actual.add("entity_uuid",row.get("entity_uuid"));
            actual.addProperty("native_uuid",e.getUuidAsString());
            actual.addProperty("entity_id",e.getId());actual.add("soul_count",row.get("soul_count"));
            actual.add("position",new Gson().toJsonTree(new double[]{e.getX(),e.getY(),e.getZ()}));out.add(actual);
        }
        return out;
    }
}

package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.Entity;
import net.minecraft.entity.TntEntity;
import java.util.*;

public final class TntReplica {
    static net.minecraft.client.world.ClientWorld world;
    static final Map<Integer,String> bound=new HashMap<>();
    public static boolean isBound(Entity e) {
        return e.getWorld()==world&&e.getUuidAsString().equals(bound.get(e.getId()));
    }
    public static boolean apply(MinecraftClient c,JsonObject view) {
        if(world!=c.world){world=c.world;bound.clear();}
        if(!view.has("tnt_entities"))return true;
        var live=new HashSet<Integer>();
        for(var v:view.getAsJsonArray("tnt_entities"))live.add(v.getAsJsonObject().get("entity_id").getAsInt());
        bound.entrySet().removeIf(entry->{
            if(live.contains(entry.getKey()))return false;
            var e=c.world.getEntityById(entry.getKey());
            if(e!=null&&e.getUuidAsString().equals(entry.getValue()))c.world.removeEntity(e.getId(),Entity.RemovalReason.DISCARDED);
            return true;
        });
        for(var v:view.getAsJsonArray("tnt_entities")) {
            var row=v.getAsJsonObject();var e=c.world.getEntityById(row.get("entity_id").getAsInt());
            if(!(e instanceof TntEntity tnt)||!e.getUuidAsString().equals(row.get("entity_uuid").getAsString()))return false;
            bound.put(e.getId(),e.getUuidAsString());
            ReplicaPose.apply(e,row);e.setVelocity(0,0,0);tnt.setFuse(row.get("fuse").getAsInt());
        }
        return true;
    }
    public static JsonArray read(MinecraftClient c,JsonObject view) {
        var out=new JsonArray();if(!view.has("tnt_entities"))return out;
        for(var v:view.getAsJsonArray("tnt_entities")) {
            var row=v.getAsJsonObject();var e=c.world.getEntityById(row.get("entity_id").getAsInt());
            if(!(e instanceof TntEntity tnt))continue;
            var actual=new JsonObject();actual.addProperty("entity_uuid",e.getUuidAsString());
            actual.addProperty("entity_id",e.getId());actual.addProperty("fuse",tnt.getFuse());
            actual.addProperty("entity_age",e.age);
            actual.add("position",new Gson().toJsonTree(new double[]{e.getX(),e.getY(),e.getZ()}));out.add(actual);
        }
        return out;
    }
}

package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.projectile.FishingBobberEntity;

public final class FishingReplica {
    static JsonObject state(JsonObject actor) {
        return actor.has("body")?actor.getAsJsonObject("body").getAsJsonObject("fishing"):null;
    }
    static FishingBobberEntity entity(MinecraftClient c,JsonObject state) {
        var e=c.world.getEntityById(state.get("entity_id").getAsInt());
        return e instanceof FishingBobberEntity b&&b.getUuidAsString().equals(state.get("entity_uuid").getAsString())?b:null;
    }
    public static boolean apply(MinecraftClient c,JsonObject actor) {
        var state=state(actor);if(state==null)return true;
        var b=entity(c,state);if(b==null||b.getPlayerOwner()==null||!b.getPlayerOwner().getUuidAsString().equals(actor.get("entity_uuid").getAsString()))return false;
        ReplicaPose.apply(b,state);return true;
    }
    public static JsonArray read(MinecraftClient c,JsonObject view) {
        var out=new JsonArray();
        for(var item:view.getAsJsonArray("actors")) {
            var state=state(item.getAsJsonObject());if(state==null)continue;
            var b=entity(c,state);if(b==null)continue;
            var row=new JsonObject();row.addProperty("entity_uuid",b.getUuidAsString());
            row.addProperty("owner_entity_uuid",b.getPlayerOwner()==null?"":b.getPlayerOwner().getUuidAsString());
            row.add("position",new Gson().toJsonTree(new double[]{b.getX(),b.getY(),b.getZ()}));out.add(row);
        }
        return out;
    }
}

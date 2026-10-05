package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.LivingEntity;

final class EquipmentReplicaSet {
    static JsonArray source(JsonObject view) {
        return view.getAsJsonArray(view.has("equipment_actors")?"equipment_actors":"actors");
    }
    static LivingEntity entity(MinecraftClient c,JsonObject actor) {
        var e=c.world.getEntityById(actor.get("entity_id").getAsInt());
        return e instanceof LivingEntity living&&e.getUuidAsString().equals(actor.get("entity_uuid").getAsString())?living:null;
    }
    static boolean apply(MinecraftClient c,JsonObject view) {
        for(var entry:source(view)) {
            var actor=entry.getAsJsonObject();var e=entity(c,actor);
            if(e!=null&&!ReplicaEquipment.apply(e,actor))return false;
        }
        return true;
    }
    static JsonObject read(MinecraftClient c,JsonObject view) {
        var out=new JsonObject();
        for(var entry:source(view)) {
            var actor=entry.getAsJsonObject();var e=entity(c,actor);
            if(e!=null)out.add(actor.get("actor_uuid").getAsString(),ReplicaEquipment.read(e));
        }
        return out;
    }
}

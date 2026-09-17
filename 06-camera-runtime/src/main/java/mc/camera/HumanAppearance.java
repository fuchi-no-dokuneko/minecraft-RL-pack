package mc.camera;

import com.google.gson.*;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.network.AbstractClientPlayerEntity;
import net.minecraft.client.util.DefaultSkinHelper;
import net.minecraft.client.util.SkinTextures;
import java.util.*;

public final class HumanAppearance {
    static final Map<String,SkinTextures> actors=new HashMap<>();
    static JsonArray source(JsonObject view){return view.getAsJsonArray(view.has("appearance_actors")?"appearance_actors":"actors");}
    public static void bind(MinecraftClient c,JsonObject view) {
        actors.clear();
        for(var entry:source(view)) {
            var a=entry.getAsJsonObject();
            if(a.get("species").getAsString().startsWith("human_")) {
                actors.put(a.get("entity_uuid").getAsString(),DefaultSkinHelper.getSkinTextures(UUID.fromString(a.get("actor_uuid").getAsString())));
                var entity=c.world.getEntityById(a.get("entity_id").getAsInt());
                if(entity instanceof AbstractClientPlayerEntity p&&entity.getUuidAsString().equals(a.get("entity_uuid").getAsString()))ReplicaAnimation.apply(p,a);
            }
        }
    }
    public static SkinTextures skin(String entity){return actors.get(entity);}
    public static void clear(){actors.clear();}
    public static JsonArray read(MinecraftClient c,JsonObject view) {
        var result=new JsonArray();
        for(var entry:source(view)) {
            var a=entry.getAsJsonObject();var entity=c.world.getEntityById(a.get("entity_id").getAsInt());
            if(entity instanceof AbstractClientPlayerEntity player&&actors.containsKey(player.getUuidAsString())) {
                var s=new JsonObject();s.add("actor_uuid",a.get("actor_uuid"));s.addProperty("entity_uuid",player.getUuidAsString());
                s.addProperty("texture",player.getSkinTextures().texture().toString());
                s.addProperty("model",player.getSkinTextures().model().name());s.addProperty("entity_age",player.age);
                s.add("limb_animation",ReplicaAnimation.read(player));result.add(s);
            }
        }
        return result;
    }
}

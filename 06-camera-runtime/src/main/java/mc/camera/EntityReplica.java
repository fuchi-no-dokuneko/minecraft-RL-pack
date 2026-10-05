package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.LivingEntity;

public final class EntityReplica {
    public static boolean apply(MinecraftClient c,JsonObject fence) {
        RenderEnvironment.apply(c,fence);
        SpriteClock.apply(c,fence);
        HumanAppearance.bind(c,fence);
        if(!EquipmentReplicaSet.apply(c,fence))return false;
        if(!VehicleReplica.apply(c,fence))return false;
        if(!SoulReplica.apply(c,fence))return false;
        if(!TntReplica.apply(c,fence))return false;
        var camera=fence.getAsJsonObject("camera");boolean first=camera.has("mode")&&camera.get("mode").getAsString().equals("first_person");
        c.setCameraEntity(c.player);boolean focused=false;
        for(var item:fence.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();if(!a.get("life_state").getAsString().equals("ALIVE"))continue;
            if(!FishingReplica.apply(c,a))return false;
            var e=c.world.getEntityById(a.get("entity_id").getAsInt());
            if(e==null||!e.getUuidAsString().equals(a.get("entity_uuid").getAsString()))return false;
            ReplicaPose.apply(e,a);
            if(e instanceof LivingEntity living&&!ReplicaEquipment.apply(living,a))return false;
            if(e instanceof LivingEntity living){living.bodyYaw=living.prevBodyYaw=e.getYaw();living.headYaw=living.prevHeadYaw=e.getYaw();ReplicaAnimation.apply(living,a);}
            boolean selected=camera.has("actor_uuid")?a.get("actor_uuid").equals(camera.get("actor_uuid")):!focused;
            if(first&&selected){c.setCameraEntity(e);focused=true;}
        }
        return true;
    }
}

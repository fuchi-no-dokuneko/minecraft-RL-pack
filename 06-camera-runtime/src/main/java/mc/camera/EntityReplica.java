package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.LivingEntity;

public final class EntityReplica {
    public static boolean apply(MinecraftClient c,JsonObject fence) {
        RenderEnvironment.apply(c,fence);
        HumanAppearance.bind(c,fence);
        var camera=fence.getAsJsonObject("camera");boolean first=camera.has("mode")&&camera.get("mode").getAsString().equals("first_person");
        c.setCameraEntity(c.player);boolean focused=false;
        for(var item:fence.getAsJsonArray("actors")) {
            var a=item.getAsJsonObject();if(!a.get("life_state").getAsString().equals("ALIVE"))continue;
            var e=c.world.getEntityById(a.get("entity_id").getAsInt());
            if(e==null||!e.getUuidAsString().equals(a.get("entity_uuid").getAsString()))return false;
            if(a.has("entity_age"))e.age=a.get("entity_age").getAsInt();
            var p=a.getAsJsonArray("position");double x=p.get(0).getAsDouble(),y=p.get(1).getAsDouble(),z=p.get(2).getAsDouble();
            e.setPosition(x,y,z);e.prevX=x;e.prevY=y;e.prevZ=z;
            e.lastRenderX=x;e.lastRenderY=y;e.lastRenderZ=z;
            e.setYaw(a.get("yaw").getAsFloat());e.prevYaw=e.getYaw();
            e.setPitch(a.get("pitch").getAsFloat());e.prevPitch=e.getPitch();
            if(e instanceof LivingEntity living){living.bodyYaw=living.prevBodyYaw=e.getYaw();living.headYaw=living.prevHeadYaw=e.getYaw();ReplicaAnimation.apply(living,a);}
            boolean selected=camera.has("actor_uuid")?a.get("actor_uuid").equals(camera.get("actor_uuid")):!focused;
            if(first&&selected){c.setCameraEntity(e);focused=true;}
        }
        return true;
    }
}

package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.entity.Entity;

public final class ReplicaPose {
    public static void apply(Entity e,JsonObject a) {
        if(a.has("entity_age"))e.age=a.get("entity_age").getAsInt();
        var p=a.getAsJsonArray("position");double x=p.get(0).getAsDouble(),y=p.get(1).getAsDouble(),z=p.get(2).getAsDouble();
        e.setPosition(x,y,z);e.prevX=x;e.prevY=y;e.prevZ=z;
        e.lastRenderX=x;e.lastRenderY=y;e.lastRenderZ=z;
        e.setYaw(a.get("yaw").getAsFloat());e.prevYaw=e.getYaw();
        e.setPitch(a.get("pitch").getAsFloat());e.prevPitch=e.getPitch();
    }
}

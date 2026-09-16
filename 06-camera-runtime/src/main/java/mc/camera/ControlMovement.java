package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class ControlMovement {
    public static JsonObject sample(MinecraftClient c,boolean usable) {
        var o=c.options;double forward=0,side=0;
        if(usable) {
            forward=(o.forwardKey.isPressed()?1:0)-(o.backKey.isPressed()?1:0);
            side=(o.leftKey.isPressed()?1:0)-(o.rightKey.isPressed()?1:0);
        }
        double length=Math.max(1,Math.hypot(forward,side)),yaw=Math.toRadians(c.player.getYaw());
        var m=new JsonObject();
        m.addProperty("world_dx",(-Math.sin(yaw)*forward+Math.cos(yaw)*side)/length);
        m.addProperty("world_dz",(Math.cos(yaw)*forward+Math.sin(yaw)*side)/length);
        boolean human=InputChannel.actor().get("species").getAsString().equals("human_r");
        m.addProperty("jump",usable&&human&&o.jumpKey.isPressed());
        m.addProperty("sprint",usable&&human&&o.sprintKey.isPressed());
        m.addProperty("sneak",usable&&human&&o.sneakKey.isPressed());return m;
    }
}

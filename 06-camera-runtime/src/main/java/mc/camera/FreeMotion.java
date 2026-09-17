package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;

public final class FreeMotion {
    public static void update(MinecraftClient c,JsonObject p) {
        var o=c.options;double yaw=Math.toRadians(c.player.getYaw()),pitch=Math.toRadians(c.player.getPitch());
        double forward=(o.forwardKey.isPressed()?1:0)-(o.backKey.isPressed()?1:0);
        double right=(o.rightKey.isPressed()?1:0)-(o.leftKey.isPressed()?1:0);
        double up=(o.jumpKey.isPressed()?1:0)-(o.sneakKey.isPressed()?1:0);
        double x=-Math.sin(yaw)*Math.cos(pitch)*forward-Math.cos(yaw)*right;
        double z=Math.cos(yaw)*Math.cos(pitch)*forward-Math.sin(yaw)*right;
        double y=-Math.sin(pitch)*forward+up,length=Math.max(1,Math.sqrt(x*x+y*y+z*z));
        double speed=(o.sprintKey.isPressed()?.75:.2)/length;
        p.addProperty("x",p.get("x").getAsDouble()+x*speed);
        p.addProperty("y",p.get("y").getAsDouble()+y*speed);
        p.addProperty("z",p.get("z").getAsDouble()+z*speed);
        p.addProperty("yaw",c.player.getYaw());p.addProperty("pitch",c.player.getPitch());
    }
}

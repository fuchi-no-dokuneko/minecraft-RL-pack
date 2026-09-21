package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;

public final class CameraAudience {
    public static boolean observer(String name) {
        return name.equals("Observer")||name.matches("Render_[a-z0-9_-]{1,9}");
    }
    public static boolean accepts(ServerPlayerEntity p,JsonObject camera) {
        String id=camera.get("camera_id").getAsString();
        String name=p.getGameProfile().getName();
        return p.getCommandTags().contains("mc_observer")&&
            name.equals(id.equals("uat")?"Observer":"Render_"+id);
    }
    public static void move(ServerPlayerEntity p,ServerWorld world,JsonObject pose) {
        if(p.getServerWorld()==world)return;
        p.teleport(world,pose.get("x").getAsDouble(),pose.get("y").getAsDouble(),pose.get("z").getAsDouble(),
            pose.get("yaw").getAsFloat(),pose.get("pitch").getAsFloat());
    }
}

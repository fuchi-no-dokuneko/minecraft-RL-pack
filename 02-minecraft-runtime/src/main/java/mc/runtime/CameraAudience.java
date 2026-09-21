package mc.runtime;

import com.google.gson.JsonObject;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;

public final class CameraAudience {
    public static boolean accepts(ServerPlayerEntity p,JsonObject camera) {
        String id=camera.get("camera_id").getAsString();
        String name=p.getGameProfile().getName();
        return p.getCommandTags().contains("mc_observer")&&
            (id.equals("uat")&&name.equals("Observer")||id.equals("train")&&name.equals("Render_train"));
    }
    public static void move(ServerPlayerEntity p,ServerWorld world,JsonObject pose) {
        if(p.getServerWorld()==world)return;
        p.teleport(world,pose.get("x").getAsDouble(),pose.get("y").getAsDouble(),pose.get("z").getAsDouble(),
            pose.get("yaw").getAsFloat(),pose.get("pitch").getAsFloat());
    }
}

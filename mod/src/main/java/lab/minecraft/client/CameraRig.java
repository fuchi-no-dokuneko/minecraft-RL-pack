package lab.minecraft.client;

import com.google.gson.JsonObject;
import lab.minecraft.Actor;
import lab.minecraft.Json;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.decoration.ArmorStandEntity;
import net.minecraft.entity.EntityType;

public final class CameraRig {
    public static boolean position(MinecraftClient c,JsonObject q){
        String camera=Json.str(q,"camera_id","follow");
        if(camera.equals("follow")){
            for(var entity:c.world.getEntities())if(entity instanceof Actor a &&
                a.data.actor_id.equals(Json.str(q,"actor_id","human"))){c.setCameraEntity(a);return true;}
            return false;
        }
        var anchor=new ArmorStandEntity(EntityType.ARMOR_STAND,c.world);
        if(camera.equals("top"))anchor.refreshPositionAndAngles(7,-30,7,0,90);
        else anchor.refreshPositionAndAngles(24,-43,25,135,35);
        anchor.prevX=anchor.lastRenderX=anchor.getX();
        anchor.prevY=anchor.lastRenderY=anchor.getY();
        anchor.prevZ=anchor.lastRenderZ=anchor.getZ();
        anchor.prevYaw=anchor.getYaw();anchor.prevPitch=anchor.getPitch();
        c.setCameraEntity(anchor);return true;
    }
}

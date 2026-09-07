package lab.minecraft.client;

import com.google.gson.JsonObject;
import lab.minecraft.Actor;
import lab.minecraft.Json;
import net.minecraft.client.MinecraftClient;
import net.minecraft.entity.decoration.ArmorStandEntity;
import net.minecraft.entity.EntityType;
import java.nio.file.*;

public final class CameraRig {
    private static JsonObject config;
    public static String hiddenActor="";
    public static boolean position(MinecraftClient c,JsonObject q){
        try{if(config==null)config=Json.parse(Files.readString(Path.of(System.getProperty("rl.cameras"))));}
        catch(Exception e){throw new IllegalStateException("CAMERA_CONFIG_FAILED",e);}
        String camera=Json.str(q,"camera_id","follow");
        if(!config.has(camera))throw new IllegalArgumentException("UNKNOWN_CAMERA");
        var settings=config.getAsJsonObject(camera);
        c.chunkCullingEnabled=false;c.options.hudHidden=true;c.gameRenderer.setRenderHand(false);
        c.getToastManager().clear();if(c.options.tutorialStep!=net.minecraft.client.tutorial.TutorialStep.NONE)c.getTutorialManager().setStep(net.minecraft.client.tutorial.TutorialStep.NONE);
        c.options.getFov().setValue(settings.get("fov").getAsInt());
        var anchor=new ArmorStandEntity(EntityType.ARMOR_STAND,c.world);
        hiddenActor="";
        if(camera.equals("follow")){
            Actor target=null;
            for(var entity:c.world.getEntities())if(entity instanceof Actor a &&
                a.data.actor_id.equals(Json.str(q,"actor_id","human"))){target=a;break;}
            if(target==null)return false;
            hiddenActor=target.getUuidAsString();
            anchor.refreshPositionAndAngles(target.getX(),target.getY()+target.getStandingEyeHeight()-anchor.getStandingEyeHeight(),target.getZ(),
                target.getYaw()+settings.get("yaw_offset").getAsFloat(),settings.get("pitch").getAsFloat());
        }else{
            var p=settings.getAsJsonArray("position");
            anchor.refreshPositionAndAngles(p.get(0).getAsDouble(),p.get(1).getAsDouble()-anchor.getStandingEyeHeight(),p.get(2).getAsDouble(),
                settings.get("yaw").getAsFloat(),settings.get("pitch").getAsFloat());
        }
        anchor.prevX=anchor.lastRenderX=anchor.getX();anchor.prevY=anchor.lastRenderY=anchor.getY();
        anchor.prevZ=anchor.lastRenderZ=anchor.getZ();anchor.prevYaw=anchor.getYaw();anchor.prevPitch=anchor.getPitch();
        anchor.setHeadYaw(anchor.getYaw());anchor.prevHeadYaw=anchor.getYaw();
        c.setCameraEntity(anchor);return true;
    }
}

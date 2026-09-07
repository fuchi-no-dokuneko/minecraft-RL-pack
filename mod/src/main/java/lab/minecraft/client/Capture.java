package lab.minecraft.client;

import lab.minecraft.Json;
import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import java.nio.file.*;

public final class Capture {
    private static long last=-1;
    private static JsonObject pending;
    private static int frames=0;
    private static Path root;
    public static void poll(MinecraftClient client){
        String directory=System.getProperty("rl.capture");
        if(directory==null||client.world==null||pending!=null)return;
        root=Path.of(directory);Path request=root.resolve("request.json");
        if(!Files.exists(request))return;
        try{
            var q=Json.parse(Files.readString(request));long id=q.get("frame_id").getAsLong();
            if(id<=last||SyncState.current==null)return;
            if(!q.get("episode_id").equals(SyncState.current.get("episode_id"))||
               !q.get("server_tick").equals(SyncState.current.get("tick")))return;
            if(!CameraRig.position(client,q))return;
            pending=q;frames=0;
        }catch(Exception e){lab.minecraft.RlMod.LOG.error("Capture request failed",e);}
    }
    public static void frame(MinecraftClient client){
        if(pending==null||++frames<3)return;
        try{
            long id=pending.get("frame_id").getAsLong();var result=pending.deepCopy();
            result.addProperty("renderer","fabric_opengl");
            result.addProperty("ready",false);
            result.addProperty("code","CHUNK_ENTITY_BARRIER_REQUIRES_VALIDATION");
            result.addProperty("captured_at_ns",System.currentTimeMillis()*1000000L);
            try(var image=ScreenshotRecorder.takeScreenshot(client.getFramebuffer())){
                image.writeTo(root.resolve("raw-"+id+".png"));
                result.addProperty("width",image.getWidth());result.addProperty("height",image.getHeight());
            }
            Files.writeString(root.resolve("frame-"+id+".json"),result.toString());last=id;pending=null;
        }catch(Exception e){lab.minecraft.RlMod.LOG.error("Observer capture failed",e);pending=null;}
    }
}

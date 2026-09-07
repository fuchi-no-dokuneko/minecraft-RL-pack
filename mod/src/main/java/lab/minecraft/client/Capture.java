package lab.minecraft.client;

import lab.minecraft.Json;
import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;

public final class Capture {
    private static long last=-1,started;
    private static JsonObject pending;
    public static JsonObject label;
    private static int frames=0;
    private static Path root;
    public static void poll(MinecraftClient client){
        ObserverReady.publish(client);
        String directory=System.getProperty("rl.capture");
        if(directory==null||client.world==null||pending!=null)return;
        root=Path.of(directory);Path request=root.resolve("request.json");
        if(!Files.exists(request))return;
        try{
            var q=Json.parse(Files.readString(request));long id=q.get("frame_id").getAsLong();
            if(id<=last)return;
            pending=q;label=q;frames=0;started=System.nanoTime();CameraRig.position(client,q);
        }catch(Exception e){lab.minecraft.RlMod.LOG.error("Capture request failed",e);}
    }
    public static void frame(MinecraftClient client){
        if(pending==null)return;
        try{
            String code=RenderBarrier.check(client,pending);
            if(code.equals("OK"))code=ResourceState.ensure(client,pending);
            if(!CameraRig.position(client,pending))code="CAMERA_ACTOR_NOT_LOADED";
            if(client.getOverlay()!=null)code="RESOURCE_OVERLAY";
            else if(client.currentScreen!=null)code="SCREEN_BLOCKING";
            if(code.equals("OK")){if(++frames<5)return;}
            else{frames=0;if(System.nanoTime()-started<15000000000L)return;}
            FrameWriter.write(client,root,pending,code);
            last=pending.get("frame_id").getAsLong();pending=null;
        }catch(Exception e){lab.minecraft.RlMod.LOG.error("Observer capture failed",e);pending=null;}
    }
}

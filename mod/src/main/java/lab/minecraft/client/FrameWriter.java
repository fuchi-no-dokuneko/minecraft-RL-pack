package lab.minecraft.client;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.util.ScreenshotRecorder;
import java.nio.file.*;

public final class FrameWriter {
    public static void write(MinecraftClient c,Path root,JsonObject q,String code)throws Exception{
        long id=q.get("frame_id").getAsLong();var result=q.deepCopy();
        result.addProperty("renderer","fabric_opengl");result.addProperty("ready",code.equals("OK"));
        result.addProperty("code",code);result.addProperty("resource_loaded_at_ns",ResourceState.loadedAt);
        result.addProperty("captured_at_ns",System.currentTimeMillis()*1000000L);
        var camera=c.gameRenderer.getCamera();
        result.addProperty("camera_position",camera.getPos().toString());
        result.addProperty("camera_pitch",camera.getPitch());result.addProperty("camera_yaw",camera.getYaw());
        result.addProperty("camera_entity",c.getCameraEntity().getType().toString());
        if(code.equals("OK")){
            result.addProperty("craftground_capture_ns",CraftCapture.write(c.getFramebuffer(),root.resolve("rgb-"+id+".bin")));
            try(var image=ScreenshotRecorder.takeScreenshot(c.getFramebuffer())){
                image.writeTo(root.resolve("raw-"+id+".png"));
                result.addProperty("width",image.getWidth());result.addProperty("height",image.getHeight());
            }
        }
        Path temp=root.resolve("frame-"+id+".tmp");Files.writeString(temp,result.toString());
        Files.move(temp,root.resolve("frame-"+id+".json"),StandardCopyOption.REPLACE_EXISTING,StandardCopyOption.ATOMIC_MOVE);
    }
}

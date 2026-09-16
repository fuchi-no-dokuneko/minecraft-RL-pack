package mc.camera;

import com.google.gson.JsonObject;
import net.minecraft.client.MinecraftClient;
import java.nio.file.*;

public final class FrameDiagnostics {
    static long next;
    public static boolean waiting(MinecraftClient c,String reason) {
        long now=System.nanoTime();
        if(now>=next&&now-ClientFence.received>500_000_000L) {
            next=now+500_000_000L;var d=new JsonObject();
            d.addProperty("frame_id",ClientFence.pending.get("frame_id").getAsString());
            d.addProperty("reason",reason);d.addProperty("elapsed_ms",(now-ClientFence.received)/1e6);
            d.addProperty("fps",c.getCurrentFps());d.addProperty("chunks",c.worldRenderer.getChunksDebugString());
            try {Files.writeString(Path.of(System.getProperty("camera.data"),"frame-wait.json"),d.toString());}
            catch(Exception error){System.err.println("FRAME_DIAGNOSTICS_FAILED "+error);}
        }
        return false;
    }
}
